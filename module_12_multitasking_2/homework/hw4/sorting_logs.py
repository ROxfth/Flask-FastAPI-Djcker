from datetime import datetime
from threading import Thread
import time
import requests
from queue import Queue

url = 'http://127.0.0.1:8080/timestamp/'


def write_log(queue: Queue, log_file: str) -> None:
    """
    Функция для записи лога в файл
    :param queue: Queue - queue
    :param log_file: str - имя лог файла
    """
    while not queue.empty():
        timestamp = queue.get()
        response = requests.get(f'{url}{timestamp}')
        date = response.text
        log_entry = f'{timestamp} {date}\n'

        with open(log_file, 'a') as file:
            file.write(log_entry)

        time.sleep(1)
        queue.task_done()


def worker_thread(queue: Queue):
    """
    Функция для работы потока
    :param queue: Queue - queue
    """
    for _ in range(20):
        timestamp = int(datetime.now().timestamp())
        queue.put(timestamp)
        time.sleep(1)


if __name__ == '__main__':
    queue: Queue = Queue()
    threads: list[Thread] = []

    for i in range(10):
        thread: Thread = Thread(target=worker_thread, args=(queue, i + 1))
        threads.append(thread)
        thread.start()

    logger_thread: Thread = Thread(target=write_log, args=(queue, 'sort_log.txt'))
    logger_thread.start()

    for thread in threads:
        thread.join()

    queue.join()
    logger_thread.join()

    with open('sort_log.txt', 'r') as file:
        lines = file.readlines()
        lines.sort()

    with open('sort_log.txt', 'a') as file:
        file.writelines(lines)

    print('Логи записаны и отсортированы в sort_log.txt')
