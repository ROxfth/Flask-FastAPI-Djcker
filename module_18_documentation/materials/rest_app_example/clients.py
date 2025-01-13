import json
import requests
import logging

logging.basicConfig(level=logging.DEBUG)
# WSGIRequestHandler.protocol_version = "HTTP/1.1"


class BookClient:
    URL: str = 'http://127.0.0.1:5000/api/books'
    TIMEOUT: int = 5

    def __init__(self):
        self.session = requests.Session()  # скрывает всю логику по установлению соединения, + к производительности,
        # если делаем более одного запроса к API

    def get_all_books(self) -> dict:
        response = self.session.get(self.URL, timeout=self.TIMEOUT)
        return response.json()

    def add_new_book(self, data: dict):
        response = self.session.post(self.URL, json=data, timeout=self.TIMEOUT)  # timeout - нужно указывать этот
        # параметр для лучшего контроля
        if response.status_code == 201:
            return response.json()
        else:
            raise ValueError(f'Неверные параметры. Ответ: {response.json()}')


class AuthorClient:
    URL: str = 'http://127.0.0.1:5000/api/authors'
    TIMEOUT: int = 5

    def __init__(self):
        self.session = requests.Session()

    def get_all_authors(self) -> dict:
        response = self.session.get(self.URL, timeout=self.TIMEOUT)
        return response.json()

    def add_new_author(self, data: dict):
        response = self.session.post(self.URL, json=data, timeout=self.TIMEOUT)
        if response.status_code == 201:
            return response.json()
        else:
            raise ValueError(f'Неверные параметры. Ответ: {response.json()}')


if __name__ == '__main__':
    client_book = BookClient()
    client_book.session.post(
        client_book.URL,
        data=json.dumps({'title': '12321412', 'author': 3}),
        headers={'content-type': 'application/json'}
    )
    client_author = BookClient()
    client_author.session.post(
        client_author.URL,
        data=json.dumps({'first_name': 'Антон', 'last_name': 'Чехов', 'middle_name': 'Павлович'}),
        headers={'content-type': 'application/json'}
    )
