import asyncio
import aiohttp
from pathlib import Path
from typing import Coroutine, Any
from aiohttp import ClientPayloadError

URL: str = 'https://cataas.com/cat'
CATS_WE_WANT: int = 10
OUT_PATH: Path = Path(__file__).parent / 'cats'
OUT_PATH.mkdir(exist_ok=True, parents=True)
OUT_PATH = OUT_PATH.absolute()


async def get_cat(client: aiohttp.ClientSession, idx: int) -> None:
    """
    Асинхронно загружает изображение кота с указанным индексом.
    :param client: aiohttp.ClientSession - сессия HTTP-клиента для выполнения запроса.
    :param idx: int - индекс изображения кота для сохранения.
    :return: - None
    """
    try:
        async with client.get(URL) as response:
            print(response.status)
            result: bytes = await response.read()
            await write_to_disk(result, idx)
    except (aiohttp.ClientError, ClientPayloadError) as e:
        print(f'Error {idx}: {e}')


def write_to_file(content: bytes, id: int) -> None:
    """
    Синхронно записывает содержимое в файл на диск.
    :param content: bytes - байтовое содержимое для записи.
    :param id: int - идентификатор файла для формирования имени.
    :return: - None
    """
    file_path: Path = OUT_PATH / f'{id}.png'
    with open(file_path, mode='wb') as f:
        f.write(content)


async def write_to_disk(content: bytes, id: int) -> None:
    """
    Асинхронно планирует запись содержимого на диск.
    :param content: bytes - байтовое содержимое для записи.
    :param id: int - идентификатор файла для формирования имени.
    :return: - None
    """
    loop: asyncio.AbstractEventLoop = asyncio.get_running_loop()
    await loop.run_in_executor(None, write_to_file, content, id)


async def get_all_cats():
    """
    Асинхронно загружает указанное количество изображений котов.
    :return: - None
    """
    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(15)) as client:
        tasks: list[Coroutine[Any, Any, None]] = [get_cat(client, i) for i in range(CATS_WE_WANT)]
        return await asyncio.gather(*tasks)


def main():
    """
    Запуск всей программы.
    :return: - None
    """
    asyncio.run(get_all_cats())
    print(f'{CATS_WE_WANT} изображений с котами загружено!')


if __name__ == '__main__':
    main()
