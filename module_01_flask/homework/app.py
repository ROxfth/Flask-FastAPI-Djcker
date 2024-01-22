import datetime
import os
import random
import re

from flask import Flask
from functools import lru_cache
from typing import Any

app: Flask = Flask(__name__)
cars: str = 'Chevrolet, Renault, Ford, Lada.'
cats: list[str] = ['орниш-рекс', 'русская голубая', 'шотландская вислоухая', 'мейн-кун', 'манчкин']
current_time: datetime = datetime.datetime.now()
BASE_DIR: Any = os.path.dirname(os.path.abspath(__file__))
BOOK_FILE: str = os.path.join(BASE_DIR, 'war_and_peace.txt')
counter: int = 0


@app.route('/hello_world')
def func_hello_world() -> str:
    """Функция, для обработки эндпоинта /hello_world."""
    return 'Привет, мир!'


@app.route('/cars')
def func_cars() -> str:
    """Функция, для обработки эндпоинта /cars."""
    global cars
    return cars


@app.route('/cats')
def func_cats() -> Any:
    """Функция, для обработки эндпоинта /cats."""
    global cats
    return random.choice(cats)


@app.route('/get_time/now')
def func_get_time_now() -> str:
    """Функция, для обработки эндпоинта /get_time/now."""
    global current_time
    return f'Точное время: {current_time}'


@app.route('/get_time/future')
def func_get_time_future() -> str:
    """Функция, для обработки эндпоинта /get_time/future."""
    global current_time
    current_time_after_hour = datetime.timedelta(hours=1)
    return f'Точное время через час будет {str(current_time + current_time_after_hour)[11:-7]}'


@lru_cache
def book_cache() -> Any:
    """Функция, для кеширования."""
    global BOOK_FILE
    with open(BOOK_FILE) as book:
        return [i.strip() for i in book.read().split(' ') if i.isalpha()]


@app.route('/get_random_word')
def func_get_random_word() -> Any:
    """Функция, для обработки эндпоинта /get_random_word."""
    return re.findall(r'\b\w+-*\'*\w*\b', random.choice(book_cache()))[0]


@app.route('/counter')
def func_counter() -> str:
    """Функция, для обработки эндпоинта /counter."""
    global counter
    counter += 1
    return f'Привет юзер, страница открывалась {counter} раз/а.'


if __name__ == '__main__':
    app.run(debug=True)
