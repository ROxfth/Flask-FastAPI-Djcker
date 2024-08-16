import logging
import threading
import random
import time
from typing import List

logging.basicConfig(level='INFO')
logger: logging.Logger = logging.getLogger(__name__)


class Philosopher(threading.Thread):
    """Класс Философы."""
    running: bool = True

    def __init__(self, left_fork: threading.Lock, right_fork: threading.Lock) -> None:
        """Инициализация переменных класса."""
        super().__init__()
        self.left_fork: threading.Lock = left_fork
        self.right_fork: threading.Lock = right_fork

    def run(self) -> None:
        """Цикл философа."""
        while self.running:
            logger.info(f'Философ {self.name} начал размышлять.')
            time.sleep(random.randint(1, 10))
            logger.info(f'Философ {self.name} голоден.')
            try:
                with self.left_fork, self.right_fork:
                    logger.info(f'Философ {self.name} взял обе вилки.')
                    self.dining()
            except RuntimeError:
                continue

    def dining(self) -> None:
        """Симуляция процесса еды."""
        logger.info(f'Философ {self.name} начинает есть.')
        time.sleep(random.randint(1, 10))
        logger.info(f'Философ {self.name} заканчивает есть и начинает размышлять.')


def main() -> None:
    """Запуск программы с использованием семафора."""
    forks: List[threading.Lock] = [threading.Lock() for n in range(5)]
    philosophers: List[Philosopher] = [
        Philosopher(forks[i % 5], forks[(i + 1) % 5])
        for i in range(5)
    ]
    Philosopher.running = True
    for p in philosophers:
        p.start()
    time.sleep(200)
    Philosopher.running = False
    logger.info('Теперь мы заканчиваем.')


if __name__ == '__main__':
    main()
