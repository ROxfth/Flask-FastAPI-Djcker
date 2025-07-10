import requests
import threading
from config import URL, OUT_PATH


def download_cat(idx: int) -> None:
    """
    Загрузка изображений котов в отдельном потоке.
    :param idx: int - индекс изображения кота
    :return:  - None
    """
    try:
        response: requests.Response = requests.get(URL, timeout=15)
        if response.status_code == 200:
            with open(OUT_PATH / f'thread_{idx}.png', 'wb') as f:
                f.write(response.content)
    except Exception as e:
        print(f'[Thread] Ошибка {idx}: {e}')


def main(num_cats: int) -> None:
    """
    Запуск потоковой загрузки котов.
    :param num_cats: int - количество изображений котов для загрузки.
    :return:  - None
    """
    threads = []
    for i in range(num_cats):
        t = threading.Thread(target=download_cat, args=(i,))
        t.start()
        threads.append(t)
    for t in threads:
        t.join()
