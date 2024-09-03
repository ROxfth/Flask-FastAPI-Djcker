import logging
import multiprocessing
import requests
import sqlite3
import time

from multiprocessing.pool import ThreadPool
from http import HTTPStatus
from typing import Any

logging.basicConfig(level='INFO')
logger: logging.Logger = logging.getLogger(__name__)

URL: str = 'https://www.swapi.tech/api/people/'


def download_character(char_id: int) -> tuple[str, str, str]:
    """Скачивает одного персонажа из вселенной Звездных Войн и возвращает данные."""
    response: requests.Response = requests.get(f'{URL}{char_id}')
    if response.status_code != HTTPStatus.OK:
        raise ValueError(f'Персонажа с id={char_id} не существует.')

    data: Any = response.json()['result']['properties']
    if not data:
        raise ValueError('Данные не получены.')

    name: str = data.get('name')
    birth_year: str = data.get('birth_year')
    gender: str = data.get('gender')
    return name, birth_year, gender


def get_last_character_id(conn: sqlite3.Connection) -> int:
    """Возвращает ID последнего персонажа в базе данных."""
    with conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute('SELECT MAX(id) FROM star_wars_characters')
        return cursor.fetchone()[0] or 0


def star_wars_characters_with_processpool(conn: sqlite3.Connection, amount: int) -> float:
    """
    Скачивание 20 персонажей с использованием объекта типа Pool из модуля multiprocessing и запись их в базу данных.
    """
    last_id: int = get_last_character_id(conn)
    start_time: float = time.time()
    count_success: int = 0
    with multiprocessing.Pool(processes=multiprocessing.cpu_count()) as pool:
        for char_id in range(last_id + 1, last_id + amount + 1):
            try:
                name, birth_year, gender = pool.apply(download_character, args=(char_id,))
                with conn:
                    cursor: sqlite3.Cursor = conn.cursor()
                    cursor.execute(
                        'INSERT INTO star_wars_characters (id, name, birth_year, gender) VALUES (?, ?, ?, ?)',
                        (char_id, name, birth_year, gender),
                    )
                    conn.commit()
                count_success += 1
            except ValueError as err:
                logger.error(err)
        pool.close()
        pool.join()
    end_time: float = time.time()
    logger.info(f'Время работы программы с multiprocessing.Pool: {end_time - start_time:.4f} секунд(ы).')
    return end_time - start_time


def star_wars_characters_with_threadpool(conn: sqlite3.Connection, amount: int) -> float:
    """
    Скачивание 20 персонажей с использованием объекта типа ThreadPool из модуля multiprocessing и запись их в базу
    данных.
    """
    last_id: int = get_last_character_id(conn)
    start_time: float = time.time()
    count_success: int = 0
    with ThreadPool(processes=multiprocessing.cpu_count()) as pool:
        for char_id in range(last_id + 1, last_id + amount + 1):
            try:
                name, birth_year, gender = pool.apply(download_character, args=(char_id,))
                with conn:
                    cursor: sqlite3.Cursor = conn.cursor()
                    cursor.execute(
                        'INSERT INTO star_wars_characters (id, name, birth_year, gender) VALUES (?, ?, ?, ?)',
                        (char_id, name, birth_year, gender),
                    )
                    conn.commit()
                count_success += 1
            except ValueError as err:
                logger.error(err)
        pool.close()
        pool.join()
    end_time: float = time.time()
    logger.info(f'Время работы программы с ThreadPool: {end_time - start_time:.4f} секунд(ы).')
    return end_time - start_time


if __name__ == '__main__':
    with sqlite3.connect('star_wars_2.db', check_same_thread=False) as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute('''
               CREATE TABLE IF NOT EXISTS star_wars_characters (
                   id INTEGER PRIMARY KEY,
                   name TEXT UNIQUE,
                   birth_year TEXT,
                   gender TEXT
                   )
           ''')

        time_processpool = star_wars_characters_with_processpool(conn, 20)
        time_threadpool = star_wars_characters_with_processpool(conn, 20)
        print(f'Разница во времени: {abs(time_processpool - time_threadpool):.4f} секунд(ы).')
