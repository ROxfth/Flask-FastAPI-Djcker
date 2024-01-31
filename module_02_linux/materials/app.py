import os

from flask import Flask
from typing import Any

app = Flask(__name__)


@app.route('/hello/<username>')
def hello_world(username: Any) -> str:
    return f'Привет, {username}!'


@app.route('/even/<int:number>')
def even(number: int) -> str:
    if number % 2:
        res = 'odd'
    else:
        res = 'even'

    return f'The number {number} is <b>{res}</b>'  # <b>{res}</b> - тег жирный текст


@app.route('/compare/<float:number_1>/<float:number_2>')
def compare(number_1: float, number_2: float) -> str:
    """
    Функция для сравнения двух дробных чисел.

    :param number_1: float number 1
    :param number_2: float number 2
    :return: str
    """
    if number_1 < number_2:
        result = '<'
    elif number_1 > number_2:
        result = '>'
    else:
        result = '=='

    return f'<h3>Compare</h3> {number_1} {result} {number_2}'  # <h3>Compare</h3> - тег заголовка


@app.route('/check_exists/<path:file_path>')  # <path:file_path> - path это строка разделенная /
def check_exists(file_path: Any) -> tuple[str, int]:
    """
    Check if file with relative path exists in file system

    :param file_path: the relative path
    :return: http response
    """
    file_exists = os.path.exists(file_path)  # os.path.exists(file_path) - стандартная библиотека, кот опред сущ ли файл
    result = 'exists' if file_exists else 'does not exist'
    status_code = 200 if file_exists else 404

    return f'File <i>{file_path}</i> {result}', status_code  # <i>{file_path}</i> - тег наклонный текст


if __name__ == "__main__":
    app.run(debug=True)
