import time
import requests
from typing import Any
from concurrent.futures import ThreadPoolExecutor


class BookClient:
    """ Клиент для работы с API книг. """
    URL: str = 'http://127.0.0.1:5000/api/books'
    TIMEOUT: int = 5

    def __init__(self):
        """ Инициализация переменных класса. """
        self.session = requests.Session()

    def get_all_books(self) -> dict:
        """
        Получение списка всех книг
        :return: dict - список всех книг
        """
        response = self.session.get(self.URL, timeout=self.TIMEOUT)
        return response.json()

    def add_new_book(self, data: dict) -> dict[str, Any]:
        """
        Добавление новой книги
        :param data: dict - параметры новой книги
        :return: dict - данные о созданной книге
        """
        response = self.session.post(self.URL, json=data, timeout=self.TIMEOUT)
        if response.status_code == 200 or response.status_code == 201:
            return response.json()
        else:
            raise ValueError(f'Неверные параметры. Ответ: {response.json()}')


class AuthorClient:
    """ Клиент для работы с API авторов. """
    URL: str = 'http://127.0.0.1:5000/api/authors'
    TIMEOUT: int = 5

    def __init__(self):
        """ Инициализация переменных класса. """
        self.session = requests.Session()

    def get_all_authors(self) -> dict:
        """
        Получение списка всех авторов
        :return: dict - список всех авторов
        """
        response = self.session.get(self.URL, timeout=self.TIMEOUT)
        return response.json()

    def add_new_author(self, data: dict) -> dict[str, Any]:
        """
        Добавление нового автора
        :param data: dict - параметры нового автора
        :return: dict - данные о создании нового автора
        """
        response = self.session.post(self.URL, json=data, timeout=self.TIMEOUT)
        if response.status_code == 200 or response.status_code == 201:
            return response.json()
        else:
            raise ValueError(f'Неверные параметры. Ответ: {response.json()}')


class ApiTestRunner:
    """ Класс для запуска тестов API. """
    def __init__(self):
        """ Инициализация переменных класса """
        self.book_client = BookClient()
        self.author_client = AuthorClient()

    def run_requests(
            self, num_requests: int, use_threading: bool = False, test_post: bool = False
    ) -> float:
        """
        Выполнение запросов и замер времени
        :param num_requests: int - количество запросов
        :param use_threading: bool - использование многопоточности
        :param test_post: bool - переключение между GET и POST
        :return: float - время выполнения запроса в секундах
        """
        start_time: float = time.time()

        if use_threading:
            with ThreadPoolExecutor(max_workers=12) as executor:
                if test_post:
                    futures: list = [
                        executor.submit(self.book_client.add_new_book, data={'title': f'Book {i}', 'author': i}) for
                        i in range(num_requests)]  # для post
                else:
                    futures: list = [executor.submit(self.book_client.get_all_books) for _ in
                               range(num_requests)]  # для get
                for future in futures:
                    future.result()
        else:
            if test_post:
                for i in range(num_requests):
                    self.book_client.add_new_book(data={'title': f'Book {i}', 'author': i})  # для post
            else:
                for _ in range(num_requests):
                    self.book_client.get_all_books()  # для get

        end_time: float = time.time()
        return end_time - start_time


def run_tests() -> None:
    """ Запуск тестов. """
    test_runner = ApiTestRunner()

    num_requests_list: list[int] = [10, 100, 1000]
    results: dict[int, dict] = {}

    for num_requests in num_requests_list:
        results[num_requests] = {}
        # -S -T
        time_taken = test_runner.run_requests(num_requests, use_threading=False, test_post=False)
        results[num_requests]['-S -T'] = time_taken

        # -S +T
        time_taken = test_runner.run_requests(num_requests, use_threading=True, test_post=False)
        results[num_requests]['-S +T'] = time_taken

        # +S -T
        time_taken = test_runner.run_requests(num_requests, use_threading=False, test_post=False)
        results[num_requests]['+S -T'] = time_taken

        # +S +T
        time_taken = test_runner.run_requests(num_requests, use_threading=True, test_post=False)
        results[num_requests]['+S +T'] = time_taken

    for num_requests in num_requests_list:
        print(f'{num_requests}\t'
              f'{results[num_requests]["-S -T"]:.4f}\t'
              f'{results[num_requests]["-S +T"]:.4f}\t'
              f'{results[num_requests]["+S -T"]:.4f}\t'
              f'{results[num_requests]["+S +T"]:.4f}\t'
              )


if __name__ == '__main__':
    run_tests()
