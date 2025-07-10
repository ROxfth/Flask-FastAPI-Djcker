import requests
from multiprocessing import Pool
from config import URL, OUT_PATH


def download_cat(idx: int) -> None:
    """
    Загрузка изображений котов в отдельном процессе.
    :param idx: int - индекс изображения кота
    :return:  - None
    """
    try:
        response: requests.Response = requests.get(URL, timeout=15)
        if response.status_code == 200:
            with open(OUT_PATH / f'proc_{idx}.png', 'wb') as f:
                f.write(response.content)
    except Exception as e:
        print(f'[Process] Ошибка {idx}: {e}')


def main(num_cats: int) -> None:
    """
    Запуск загрузки котов с использованием процессов.
    :param num_cats: int - количество изображений котов для загрузки.
    :return:  - None
    """
    with Pool() as pool:
        pool.map(download_cat, range(num_cats))
