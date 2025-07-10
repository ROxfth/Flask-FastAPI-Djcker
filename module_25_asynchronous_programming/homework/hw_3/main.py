import aiohttp
import asyncio
import argparse
import logging
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger: logging.Logger = logging.getLogger(__name__)


class WebCrawler:
    """Класс для асинхронного интернет-краулера."""
    def __init__(
            self, start_url: str = 'https://yandex.com.am/pogoda/ru?lat=58.14723587&lon=38.04318619',
            max_depth: int = 3,
            output_file: str = 'crawled_links.txt'
    ) -> None:
        """
        Инициализация интернет-краулера.
        :param start_url: str - начальный URL.
        :param max_depth: int - количество рекурсий.
        :param output_file: str - файл для сохранения.
        """
        self.start_url: str = start_url
        self.max_depth: int = max_depth
        self.output_file: str = output_file
        self.visited_urls: set[str] = set()
        self.external_links: set[str] = set()
        self.domain: str = urlparse(start_url).netloc

    async def fetch_page(self, session: aiohttp.ClientSession, url: str) -> str:
        """Асинхронный запрос страницы и возврат её содержимого"""
        try:
            async with session.get(url, timeout=10) as response:
                if response.status == 200:
                    return await response.text()
                else:
                    logger.warning(f'Не удалось загрузить {url}: Статус {response.status}')
                    return ''
        except Exception as e:
            logger.error(f'Ошибка при загрузке {url}: {str(e)}')
            return ''

    def extract_links(self, html: str, base_url: str) -> list[str]:
        """
        Извлечение всех внешних ссылок из HTML.
        :param html: str - содержимое страницы.
        :param base_url: str - базовый URL страницы.
        """
        try:
            soup: BeautifulSoup = BeautifulSoup(html, 'html.parser')
            links: set[str] = set()

            for anchor in soup.find_all('a', href=True):
                href = anchor['href']
                absolute_url = urljoin(base_url, href)

                parsed_url = urlparse(absolute_url)
                if parsed_url.netloc and parsed_url.netloc != self.domain:
                    if parsed_url.scheme in ['http', 'https']:
                        links.add(absolute_url)

            return list(links)
        except Exception as e:
            logger.error(f'Ошибка при парсинге HTML: {str(e)}')
            return []

    def save_links(self):
        """Сохранение собранных ссылок в файл."""
        try:
            with open(self.output_file, 'w', encoding='utf-8') as f:
                for link in sorted(self.external_links):
                    f.write(f'{link}\n')
            logger.info(f'Ссылки сохранены в {self.output_file}')
        except Exception as e:
            logger.error(f'Ошибка при сохранении ссылок: {str(e)}')

    async def crawl(self, url: str, depth: int, session: aiohttp.ClientSession) -> None:
        """
        Рекурсивный обход ссылок.
        :param url: str - URL текущей страницы.
        :param depth: int - глубина рекурсии.
        :param session: aiohttp.ClientSession - сессия для HTTP-запросов.
        """
        if depth > self.max_depth or url in self.visited_urls:
            return

        self.visited_urls.add(url)
        logger.info(f'Обработка {url} на глубине {depth}')

        html: str = await self.fetch_page(session, url)
        if not html:
            return

        links: list[str] = self.extract_links(html, url)
        self.external_links.update(links)

        soup: BeautifulSoup = BeautifulSoup(html, 'html.parser')
        internal_links: list[str] = []
        for anchor in soup.find_all('a', href=True):
            href = urljoin(url, anchor['href'])
            parsed_href = urlparse(href)
            if parsed_href.netloc == self.domain and parsed_href.scheme in ['http', 'https']:
                if href not in self.visited_urls:
                    internal_links.append(href)

        tasks = [self.crawl(link, depth + 1, session) for link in internal_links]
        await asyncio.gather(*tasks)

    async def run(self) -> None:
        """Запуск интернет-краулера."""
        async with aiohttp.ClientSession() as session:
            await self.crawl(self.start_url, 1, session)
            self.save_links()


def main():
    parser = argparse.ArgumentParser(description='Асинхронный интернет-краулер для yandex.com.am')
    parser.add_argument('--url', default='https://yandex.com.am/pogoda/ru?lat=58.14723587&lon=38.04318619',
                        help='Начальный URL для обхода')
    parser.add_argument('--depth', type=int, default=3, help='Максимальная глубина обхода')
    parser.add_argument('--output', default='crawled_links.txt', help='Файл для сохранения ссылок')
    args = parser.parse_args()

    crawler = WebCrawler(args.url, args.depth, args.output)
    asyncio.run(crawler.run())


if __name__ == '__main__':
    main()
