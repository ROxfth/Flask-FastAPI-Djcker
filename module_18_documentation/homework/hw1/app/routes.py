import marshmallow
from http import HTTPStatus
from typing import Any
from jsonschema.exceptions import ValidationError
from flasgger import Swagger, swag_from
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
    get_book_by_id,
    update_book_by_id,
    delete_book_by_id,
    get_author_by_id,
    delete_author_by_id,
)
from schemas import BookSchema, AuthorSchema

app: Flask = Flask(__name__)
api: Api = Api(app)
swagger = Swagger(app)


@api.route('/api/books')
class BookList(Resource):
    """ Список книг. """
    @swag_from('./books_yaml/book_list_get.yml')
    def get(self) -> tuple[Response, int]:
        """
        Получение списка книг
        :return: tuple[Response, int] - список книг
        """
        schema: BookSchema = BookSchema()
        return schema.dump(get_all_books(), many=True), HTTPStatus.OK

    @swag_from('./books_yaml/book_list_post.yml')
    def post(self) -> tuple[dict[str, list[str | bytes] | str | list | dict], HTTPStatus]:
        """
        Создание новой книги
        :return: tuple[Response, HTTPStatus] - информация о созданной книге
        """
        data: Any = request.get_json()
        schema: BookSchema = BookSchema()
        try:
            book = add_book(schema.load(data))
        except (marshmallow.ValidationError, ValidationError):
            return {'errors': 'Книга не создана'}, HTTPStatus.BAD_REQUEST
        return schema.dump(book), HTTPStatus.CREATED


@api.route('/api/authors')
class AuthorList(Resource):
    """ Список авторов. """
    @swag_from('./authors_json/author_list_get_json.yml')
    def get(self) -> tuple[Response, int]:
        """
        Получение списка всех авторов
        :return: - список всех авторов
        """
        schema: AuthorSchema = AuthorSchema()
        return schema.dump(get_all_authors(), many=True), HTTPStatus.OK

    @swag_from('./authors_json/author_list_post_json.yml')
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


@api.route('/api/books/<int:book_id>')
class Book(Resource):
    """ Книга. """
    @swag_from('./books_yaml/book_get.yml')
    def get(self, book_id: int) -> tuple[Response, int]:
        """
        Получение книги по id
        :param book_id: int - id книги
        :return: tuple[Response, int] - информация о книге
        """
        schema: BookSchema = BookSchema()
        return schema.dump(get_book_by_id(book_id)), HTTPStatus.OK

    @swag_from('./books_yaml/book_put.yml')
    def put(self, book_id: int) -> tuple[Response, HTTPStatus] | Response:
        """
        Обновление книги
        :param book_id: int - id книги
        :return: tuple[Response, HTTPStatus] | Response - обновленная информация о книге
        """
        data: Any = request.get_json()
        schema: BookSchema = BookSchema()
        try:
            book_data = schema.load(data)
        except ValidationError as exc:
            return exc.messages, HTTPStatus.BAD_REQUEST

        book = get_book_by_id(book_id)
        book.title = book_data.title
        book.author = book_data.author
        update_book_by_id(book)
        return schema.dump(book)

    @swag_from('./books_yaml/book_delete.yml')
    def delete(self, book_id: int) -> tuple[Response, int]:
        """
        Удаление книги по id.
        :param book_id: int - id книги
        :return: tuple[Response, int] - информация о книге
        """
        schema: BookSchema = BookSchema()
        return schema.dump(delete_book_by_id(book_id)), HTTPStatus.OK


@api.route('/api/authors/<int:author_id>')
class Author(Resource):
    """ Клас автор """

    @swag_from('./authors_json/author_get_json.yml')
    def get(self, author_id: int) -> tuple[Response, int] | tuple[dict[str, str], int]:
        """
        Получение информации об авторе по id
        :param author_id: int - id автора
        :return: - список книг автора
        """
        author = get_author_by_id(author_id)
        if author:
            schema: AuthorSchema = AuthorSchema()
            return schema.dump(author), HTTPStatus.OK
        return {'message': 'Автор не найден или у него нет книг'}, HTTPStatus.NOT_FOUND

    @swag_from('./authors_json/author_get_json.yml')
    def delete(self, author_id: int):
        """
        Удаление автора и его книг
        :param author_id: int - id автора
        :return:
        """
        if get_author_by_id(author_id) is None:
            return {'message': 'Автор не найден'}, HTTPStatus.NOT_FOUND
        if delete_author_by_id(author_id):
            return {}, 204
        return {'message': 'Автор не найден'}, HTTPStatus.NOT_FOUND


if __name__ == '__main__':
    init_db(initial_record_books=BOOKS, initial_record_authors=AUTHORS)
    WSGIRequestHandler.protocol_version = "HTTP/1.1"
    app.run(debug=True)
