import logging
import os
import time
import threading  # модуль threading позволяет организовать многопоточный вариант
import multiprocessing  # использование вариантов изолированных процессов
from typing import List
import requests

logging.basicConfig(level=logging.INFO)
logger: logging.Logger = logging.getLogger(__name__)

URL: str = 'https://cataas.com/cat'
OUT_PATH: str = 'temp/{}.jpeg'


def get_image(url: str, result_path: str) -> None:
    """ Функция для записи в файл ответа от url-запроса."""
    response: requests.Response = requests.get(url, timeout=(5, 5))
    if response.status_code != 200:
        return
    with open(result_path, 'wb') as ouf:
        ouf.write(response.content)


def load_images_sequential() -> None:
    """ Функция для записи 10 url-запросов в файл. """
    start: float = time.time()
    for i in range(10):
        get_image(URL, OUT_PATH.format(i))
    logger.info('Done in {:.4}'.format(time.time() - start))


def load_images_multithreading() -> None:
    """ Функция позволяет организовать многопоточность потоков. """
    start: float = time.time()
    threads: List[threading.Thread] = []
    for i in range(10):  # создание 10 потоков объект Thread модуля threading
        thread = threading.Thread(target=get_image, args=(URL, OUT_PATH.format(i)))  # Thread создает 1 обязательный
        # аргумент target=get_image(то что будет вызвано внутри потока, target - должен быть callable), аргумент args -
        # принимает все позиционные аргументы

        thread.start()  # начало вызова потока
        threads.append(thread)  # сохраняем объект в список, чтобы можно было обратиться к ним далее

    for thread in threads:
        thread.join()  # метод join() - блокирующий, он останавливает ход выполнения программы в этом месте и ждем конца
        # выполнения работы

    logger.info('Done in {:.4}'.format(time.time() - start))


def load_images_multiprocessing() -> None:
    """ Функция позволяет организовать многопоточность процессов. """
    start: float = time.time()
    procs: List[multiprocessing.Process] = []
    for i in range(100):
        proc = multiprocessing.Process(
            target=get_image,
            args=(URL, OUT_PATH.format(i)),
        )
        proc.start()
    #     procs.append(proc)
    #
    # for proc in procs:
    #     proc.join()

    logger.info('Done in {:.4}'.format(time.time() - start))


if __name__ == '__main__':
    if not os.path.exists('./temp'):
        os.mkdir('./temp')
    load_images_multiprocessing()
