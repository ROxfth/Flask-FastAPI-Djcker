import logging
import marshmallow
from http import HTTPStatus
from typing import Any
from jsonschema.exceptions import ValidationError
from werkzeug.serving import WSGIRequestHandler
from flask import Flask, request, Response
from flask_restx import Api, Resource

from models import (
    BOOKS,
    AUTHORS,
    get_all_books,
    get_all_authors,
    init_db,
    add_book,
    add_author,
)
from schemas import BookSchema, AuthorSchema

app: Flask = Flask(__name__)
api: Api = Api(app)

logging.basicConfig(level=logging.DEBUG)


class BookList(Resource):
    """ Список книг. """
    def get(self) -> tuple[Response, int]:
        """
        Получение списка книг
        :return: tuple[Response, int] - список книг
        """
        schema: BookSchema = BookSchema()
        return schema.dump(get_all_books(), many=True), HTTPStatus.OK

    def post(self) -> tuple[dict[str, list[str | bytes] | str | list | dict], HTTPStatus]:
        """
        Создание новой книги
        :return: tuple[Response, HTTPStatus] - информация о созданной книге
        """
        data: Any = request.get_json()
        schema: BookSchema = BookSchema()
        try:
            book = schema.load(data)
        except (marshmallow.ValidationError, ValidationError) as exc:
            return {'errors': exc.messages}, HTTPStatus.BAD_REQUEST

        book = add_book(book)
        return schema.dump(book), HTTPStatus.CREATED


class AuthorList(Resource):
    """ Список авторов. """

    def get(self) -> tuple[Response, int]:
        """
        Получение списка всех авторов
        :return: - список всех авторов
        """
        schema: AuthorSchema = AuthorSchema()
        return schema.dump(get_all_authors(), many=True), HTTPStatus.OK

    def post(self) -> tuple[Response, HTTPStatus]:
        """
        Добавление автора
        :return: - информация о добавленном авторе
        """
        data: Any = request.get_json()
        schema: AuthorSchema = AuthorSchema()
        try:
            author = schema.load(data)
        except ValidationError as exc:
            return exc.messages, HTTPStatus.BAD_REQUEST

        author = add_author(author)
        return schema.dump(author), HTTPStatus.CREATED


api.add_resource(BookList, '/api/books')
api.add_resource(AuthorList, '/api/authors')

if __name__ == '__main__':
    init_db(initial_record_books=BOOKS, initial_record_authors=AUTHORS)
    # WSGIRequestHandler.protocol_version = "HTTP/1.1"
    app.run(debug=True)
