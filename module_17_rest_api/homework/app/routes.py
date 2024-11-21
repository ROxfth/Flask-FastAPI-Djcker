from typing import Any

from flask import Flask, request
from flask_restx import Api, Resource
from marshmallow import ValidationError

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
    get_books_by_author_id,
    delete_author_by_id,
)
from schemas import BookSchema, AuthorSchema, BookPatchSchema

app: Flask = Flask(__name__)
api: Api = Api(app)


class BookList(Resource):
    """ Список книг. """
    def get(self) -> tuple[list | dict[str, None | bool | list | dict], int]:
        """
        Получение списка всех книг
        :return: - список всех книг
        """
        schema: BookSchema = BookSchema()
        return schema.dump(get_all_books(), many=True), 200

    def post(self) -> tuple[dict, int]:
        """
        Добавление книги
        :return: - информация о добавленной книге
        """
        data: Any = request.get_json()
        schema: BookSchema = BookSchema()
        try:
            book = schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400

        book = add_book(book)
        return schema.dump(book), 201


class AutorList(Resource):
    """ Список авторов. """
    def get(self) -> tuple[list[dict], int]:
        """
        Получение списка всех авторов
        :return: - список всех авторов
        """
        schema: AuthorSchema = AuthorSchema()
        return schema.dump(get_all_authors(), many=True), 200

    def post(self) -> tuple[list, int]:
        """
        Добавление автора
        :return: - информация о добавленном авторе
        """
        data: Any = request.get_json()
        schema: AuthorSchema = AuthorSchema()
        try:
            author = schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400

        author = add_author(author)
        return schema.dump(author), 201


class Book(Resource):
    """ Книга. """
    def get(self, book_id: int) -> tuple[list | dict[str, None | bool | list | dict], int]:
        """
        Получение книги по id
        :param book_id: int - id книги
        :return: - информация о книге
        """
        schema: BookSchema = BookSchema()
        return schema.dump(get_book_by_id(book_id)), 200

    def put(self, book_id: int) -> tuple[dict, int]:
        """
        Полное обновление книги
        :param book_id: int - id книги
        :return: - измененная информация о книге
        """
        data: Any = request.get_json()
        schema: BookSchema = BookSchema()
        try:
            book_data = schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400

        book = get_book_by_id(book_id)
        book.title = book_data.title
        book.author = book_data.author
        update_book_by_id(book)
        return schema.dump(book)

    def patch(self, book_id: int):
        """
        Частичное обновление книг
        :param book_id: int - id книги
        :return:
        """
        data: Any = request.get_json()
        book: Book | None = get_book_by_id(book_id)
        schema: BookPatchSchema = BookPatchSchema()
        try:
            book_data = schema.load(data, partial=True)
        except ValidationError as exc:
            return exc.messages, 400

        for field, value in book_data.items():
            setattr(book, field, value)

        update_book_by_id(book)
        return schema.dump(book)

    def delete(self, book_id: int) -> tuple[list | dict[str, None | bool | list | dict], int]:
        """
        Удаление книги по id.
        :param book_id: int - id книги
        :return: - удаление книги
        """
        schema: BookSchema = BookSchema()
        return schema.dump(delete_book_by_id(book_id)), 200


class Autor(Resource):
    """ Клас автор """
    def post(self) -> tuple[list, int]:
        """
        Создание автора
        :return: - информация о добавленном авторе
        """
        data: Any = request.get_json()
        schema: AuthorSchema = AuthorSchema()
        try:
            author = schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400

        author = add_author(author)
        return schema.dump(author), 201

    def get(self, author_id: int) -> tuple[list | dict[str, None | bool | list | dict], int] | tuple[dict[str, str], int]:
        """
        Просмотр всех книг автора
        :param author_id: int - id автора
        :return: - список книг автора
        """
        books = get_books_by_author_id(author_id)
        if books:
            schema: BookSchema = BookSchema(many=True)
            return schema.dump(books), 200
        return {'message': 'Автор не найден или у него нет книг'}, 404

    def delete(self, author_id: int):
        """
        Удаление автора и его книг
        :param author_id: int - id автора
        :return:
        """
        if get_author_by_id(author_id) is None:
            return {'message': 'Автор не найден'}, 404
        if delete_author_by_id(author_id):
            return {}, 204
        return {'message': 'Автор не найден'}, 404


api.add_resource(BookList, '/api/books')
api.add_resource(AutorList, '/api/authors')
api.add_resource(Book, '/api/books/<int:book_id>')
api.add_resource(Autor, '/api/authors/<int:author_id>')

if __name__ == '__main__':
    init_db(initial_record_books=BOOKS, initial_record_authors=AUTHORS)
    app.run(debug=True)
