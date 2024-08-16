import logging
from typing import Any

import requests
import threading
import time
import sqlite3

from http import HTTPStatus

logging.basicConfig(level='INFO')
logger: logging.Logger = logging.getLogger(__name__)

URL: str = 'https://www.swapi.tech/api/people/'


def star_wars_characters(conn: sqlite3.Connection, amount: int) -> None:
    """
    Скачивание 20 персонажей из вселенной Звездных Войн и запись их в базу данных.
    Замер времени работы программы.
    """
    last_id: int = get_last_character_id(conn)

    start_time: float = time.time()
    count_total: int = 1
    count_success: int = 0
    while count_success != amount and count_total < 84:
        try:
            download_character_with_cursor(conn, count_total + last_id)
            count_success += 1
        except ValueError as err:
            logger.error(err)
        finally:
            count_total += 1

    logger.info(f'Время работы программы: {time.time() - start_time:.4f} секунд(ы).')


def star_wars_characters_multithreading(conn: sqlite3.Connection, amount: int) -> None:
    """
    Скачивание 20 персонажей из вселенной Звездных Войн и запись их в базу данных.
    Замер времени работы программы с использованием потоков.
    """

    start_time: float = time.time()
    threads: list[threading.Thread] = []
    last_id: int = get_last_character_id(conn)

    for i in range(amount):
        thread: threading.Thread = threading.Thread(target=download_character_with_cursor, args=(conn, last_id + i + 1))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    logger.info(f'Время выполнения (с потоками): {time.time() - start_time:.4f} секунд')


def download_character_with_cursor(conn: sqlite3.Connection, char_id: int) -> None:
    """Скачивает одного персонажа из вселенной Звездных Войн и сохраняет его в базу данных."""
    response: requests.Response = requests.get(f'{URL}{char_id}')
    if response.status_code != HTTPStatus.OK:
        raise ValueError(f'Персонажа с id={char_id} не существует.')

    data: Any = response.json()['result']['properties']
    if not data:
        raise ValueError('Данные не получены.')

    name: str = data.get('name')
    birth_year: str = data.get('birth_year')
    gender: str = data.get('gender')

    with conn:
        try:
            cursor: sqlite3.Cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO star_wars_characters (id, name, birth_year, gender) VALUES (?, ?, ?, ?)',
                (char_id, name, birth_year, gender),
            )
            conn.commit()
        except (sqlite3.IntegrityError, sqlite3.OperationalError) as err:
            raise ValueError(str(err))


def get_last_character_id(conn: sqlite3.Connection) -> int:
    """Возвращает ID последнего персонажа в базе данных."""
    with conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute('SELECT MAX(id) FROM star_wars_characters')
        return cursor.fetchone()[0] or 0


if __name__ == '__main__':
    with sqlite3.connect('star_wars.db', check_same_thread=False) as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute('''
               CREATE TABLE IF NOT EXISTS star_wars_characters (
                   id INTEGER PRIMARY KEY,
                   name TEXT UNIQUE,
                   birth_year TEXT,
                   gender TEXT
                   )
           ''')

        star_wars_characters(conn, 20)
        star_wars_characters_multithreading(conn, 20)
