import sqlite3
from typing import Any


def number_rows_table(connect: Any) -> str:
    """
    Функция определяет сколько записей (строк) хранится в каждой таблице.

    :param connect: - подключение к БД
    :return: str - записи (строки) хранящиеся в каждой таблице
    """
    cursor: Any = connect.cursor()
    cursor.execute('SELECT name FROM sqlite_master WHERE type="table"')
    result: Any = cursor.fetchall()
    counts: str = ''
    for table in result:
        cursor.execute(f'SELECT COUNT(*) FROM {table[0]}')
        counts += f'В таблице {table[0]} строк - {cursor.fetchall()[0][0]}.\n'

    return counts


def unique_records(connect: Any) -> str:
    """
    Функция определяет сколько в таблице table_1 уникальных записей.

    :param connect: - подключение к БД;
    :return: str - возвращает сколько в таблице table_1 уникальных записей.
    """
    cursor: Any = connect.cursor()
    cursor.execute('SELECT COUNT(DISTINCT id) FROM table_1')
    result: Any = cursor.fetchall()[0][0]
    return f'Уникальные записи в table_1 - {result}'


def encountered_records(connect: Any) -> str:
    """
    Функция определяет как много записей из таблицы table_1 встречается в table_2.

    :param connect: - подключение к БД;
    :return: str - возвращает как много записей из таблицы table_1 встречается в table_2.
    """
    cursor: Any = connect.cursor()
    cursor.execute('SELECT COUNT(*) FROM table_1 t1 JOIN table_2 t2 ON t1.id = t2.id')
    result: Any = cursor.fetchall()[0][0]
    return f'Записи из таблицы table_1 встречается в table_2 - {result} раз(а).'


def all_tables_encountered_records(connect: Any) -> str:
    """
    Функция определяет как много записей из таблицы table_1 встречается и в table_2, и в table_3.

    :param connect: - подключение к БД;
    :return: str - возвращает как много записей из таблицы table_1 встречается и в table_2, и в table_3.
    """
    cursor: Any = connect.cursor()
    cursor.execute("SELECT COUNT(*) FROM table_1 t1 JOIN table_2 t2 ON t1.id = t2.id JOIN table_3 t3 ON t1.id = t3.id")
    result: Any = cursor.fetchall()[0][0]
    return f'Записи из таблицы table_1 встречается в table_2, и в table_3 - {result} раз(а).'


if __name__ == '__main__':
    with sqlite3.connect('hw_3_database.db') as conn:
        print(number_rows_table(conn))
        print(unique_records(conn))
        print(encountered_records(conn))
        print(all_tables_encountered_records(conn))
