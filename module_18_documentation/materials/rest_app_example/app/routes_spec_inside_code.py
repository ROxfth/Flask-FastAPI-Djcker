from typing import Tuple, List, Dict

from apispec.ext.marshmallow import MarshmallowPlugin
from apispec_webframeworks.flask import FlaskPlugin
from flasgger import APISpec, Swagger
from flask import Flask, request
from flask_restful import Api, Resource
from marshmallow import ValidationError
from werkzeug.serving import WSGIRequestHandler

from models import (
    DATA,
    get_all_books,
    init_db,
    add_book,
)
from schemas import BookSchema

app = Flask(__name__)
api = Api(app)

spec = APISpec(   # инициализация объекта APISpec спецификации. на вход он принимает:
    title='BooksList',  # название спецификации
    version='1.0.0',  # версию API
    openapi_version='3.0.0',  # версию openapi
    plugins=[  # плагины(часть программы, кот расширяют функционал системы)
        FlaskPlugin(),  # добавляет эндпоинты в документацию
        MarshmallowPlugin(),  # автоматически анотирует возвращаемые модели
    ],
)


class BookList(Resource):
    def get(self) -> tuple[list[dict], int]:
        # """
        # This is an endpoint for obtaining the books list.
        # ---
        # tags:
        #   - books
        # responses:
        #   200:
        #     description: Books data
        #     schema:
        #       type: array
        #       items:
        #         $ref: '#/definitions/Book'
        # """
        # responses: - возвращаем массив данных
        # 200: - статус код
        # 'type: array - тип массив'
        # $ref: '#/definitions/Book' - возвращаемый объект

        schema = BookSchema()
        return schema.dump(get_all_books(), many=True), 200

    def post(self) -> tuple[dict, int]:
        # """
        # This is an endpoint for book creation.
        # ---
        # tags:
        #   - books
        # parameters:
        #   - in: body
        #     name: new book params
        #     schema:
        #       $ref: '#/definitions/Book'
        # responses:
        #   201:
        #     description: The book has been created
        #     schema:
        #       $ref: '#/definitions/Book'
        #   400:
        #     description: Invalid book
        #     schema:
        #       $ref: '#/definitions/Book'
        # """
        #  ---  отделяет аннотацию эндпоинта от докстринг
        # документация пишется в YAML формате
        # в док есть 3 параметра:
        # tags - позволяет группировать эндпоинты
        # parameters - какие параметры ожидаем на вход в эндпоинт
        # responses - ответ от эндпоинта
        # $ref: '#/definitions/Book' - автоматически обновляет документацию в Swagger при изменении эндпоинта
        # parameters - описание того, что мы ожидаем на вход в зндпоинт
        # - in: body - где ожидаем, body - в теле запроса
        # schema:
        #       $ref: '#/definitions/Book' - подключение схемы, для описания входных параметров

        data = request.json
        schema = BookSchema()
        try:
            book = schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400

        book = add_book(book)
        return schema.dump(book), 201


template = spec.to_flasgger(  # добавление модели в спецификацию
    app,  # передаем приложение(так мы узнаем эндпоинты)
    definitions=[BookSchema],  # передаем схемы
)

# swagger = Swagger(app, template_file='../swagger.json')  # подключение SwaggerUI к нашему приложению
swagger = Swagger(app, template=template)  # подключение SwaggerUI к нашему приложению
api.add_resource(BookList, '/api/books')  # подключение ресурса списка книг BookList

if __name__ == '__main__':
    init_db(initial_records=DATA)
    # WSGIRequestHandler.protocol_version = "HTTP/1.1"
    app.run('0.0.0.0', debug=True)
