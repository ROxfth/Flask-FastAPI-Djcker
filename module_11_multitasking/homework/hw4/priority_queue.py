import logging
import queue
import random
import threading
import time
from typing import Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def random_sleep() -> None:
    time.sleep(random.randint(0, 2))


class Task:
    """Класс содержит информацию о приоритете."""

    def __init__(self, priority: int, description: Any):
        """Инициализация переменных класса."""
        self.priority = priority
        self.description = description


class Producer(threading.Thread):
    """Класс генерации задач."""

    def __init__(self, task_queue: queue.PriorityQueue):
        """Инициализация переменных класса."""
        super().__init__()
        self.task_queue = task_queue
        logger.info('Producer начал работу.')

    def run(self):
        """Добавление задач с разным приоритетом."""
        logger.info('Producer добавляет задачи в очередь.')
        for task in TASKS:
            self.task_queue.put((task.priority, task))
        logger.info('Producer закончил добавлять задачи.')


class Consumer(threading.Thread):
    """Класс использования задач согласно их приоритету."""

    def __init__(self, task_queue: queue.PriorityQueue):
        super().__init__()
        self.task_queue = task_queue
        logger.info('Consumer начал работу.')

    def run(self):
        """Обработка задач из очереди."""
        logger.info('Consumer начал обрабатывать задачи из очереди.')
        while True:
            start_time = time.time()
            priority, task = self.task_queue.get()
            random_sleep()
            logger.info(
                f'{task.description} выполняется с приоритетом {priority},    sleep({time.time() - start_time:.9f})'
            )
            if self.task_queue.empty():
                break
        logger.info('Consumer завершил обработку задач.')


def main():
    """Запуск программы."""

    task_queue = queue.PriorityQueue()
    producer = Producer(task_queue)
    consumer = Consumer(task_queue)
    producer.start()
    consumer.start()
    producer.join()
    consumer.join()


if __name__ == '__main__':
    TASKS = [
        Task(3, 'задача 1'),
        Task(5, 'задача 2'),
        Task(1, 'задача 3'),
        Task(2, 'задача 4'),
        Task(4, 'задача 5'),
        Task(6, 'задача 6'),
    ]
    main()
