import logging
import random
import threading
import time
from typing import List

FREE_TICKETS: int = 10
MAX_SEATS_IN_CINEMA: int = 30

logging.basicConfig(level=logging.INFO)
logger: logging.Logger = logging.getLogger(__name__)


def random_sleep() -> None:
    time.sleep(random.randint(0, 1))


class Seller(threading.Thread):
    """Класс кассиры."""

    def __init__(self, semaphore: threading.Semaphore) -> None:
        """Инициализация переменных класса."""
        super().__init__()
        self.sem: threading.Semaphore = semaphore
        self.tickets_sold: int = 0
        logger.info('Кассир начал работу.')

    def run(self) -> None:
        """Продажа билетов."""
        global MAX_SEATS_IN_CINEMA
        while True:
            random_sleep()
            with self.sem:
                if MAX_SEATS_IN_CINEMA <= 0:
                    break
                self.tickets_sold += 1
                MAX_SEATS_IN_CINEMA -= 1
                logger.info(f'{self.name} продан один;  {MAX_SEATS_IN_CINEMA} осталось.')
        logger.info(f'Кассир {self.name} продал {self.tickets_sold} билетов.')


class Director(threading.Thread):
    """Класс главного директора."""

    def __init__(self, semaphore: threading.Semaphore) -> None:
        """Инициализация переменных класса."""
        super().__init__()
        self.sem: threading.Semaphore = semaphore
        logger.info('Директор начал работу.')

    def run(self) -> None:
        """Работа главного директора по пополнению количества билетов."""
        global FREE_TICKETS, MAX_SEATS_IN_CINEMA
        while MAX_SEATS_IN_CINEMA:
            if FREE_TICKETS <= 4:
                with self.sem:
                    print_tickets = 10 - FREE_TICKETS % 10
                    if print_tickets > MAX_SEATS_IN_CINEMA:
                        print_tickets = MAX_SEATS_IN_CINEMA
                    FREE_TICKETS += print_tickets
                    MAX_SEATS_IN_CINEMA -= print_tickets
                    logger.info(f'Директор добавил {print_tickets} билетов; {FREE_TICKETS} осталось.')
        logger.info('Директор закончил работу.')


def main() -> None:
    """Запуск программы через семафор."""
    semaphore: threading.Semaphore = threading.Semaphore(3)
    sellers: List[Seller] = []
    for _ in range(3):
        seller = Seller(semaphore)
        seller.start()
        sellers.append(seller)

    director: Director = Director(semaphore)
    director.start()

    for seller in sellers:
        seller.join()
    director.join()


if __name__ == '__main__':
    main()
