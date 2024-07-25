import sqlite3
from sqlite3 import Connection, Cursor
from typing import Any


def poor(connect: Connection) -> str:
    """
    Функция позволяющая выяснить, сколько человек с острова N находятся за чертой бедности,
    то есть получает меньше 5000 гульденов в год.
    :param connect: Any - подключение к БД;
    :return: str - возвращает количество людей находящиеся за чертой бедности.
    """
    cursor: Cursor = connect.cursor()
    cursor.execute('SELECT COUNT(*) FROM salaries s WHERE s.salary < 5000')
    result: Any = cursor.fetchall()[0][0]
    return f'Количество людей находящиеся за чертой бедности - {result}'


def average_salary(connect: Connection) -> str:
    """
    Функция позволяющая выяснить среднюю зарплату по острову N.
    :param connect: Any - подключение к БД;
    :return: str - возвращает среднюю зарплату по острову N.
    """
    cursor: Cursor = connect.cursor()
    cursor.execute('SELECT ROUND(AVG(salary), 3) FROM salaries')
    result: Any = cursor.fetchall()[0][0]
    return f'Средняя зарплата по острову N - {result}'


def median_salary(connect: Connection) -> str:
    """
    Функция позволяющая выяснить медианную зарплату по острову N.
    :param connect: Any - подключение к БД;
    :return: str - возвращает медианную зарплату по острову N.
    """
    cursor: Cursor = connect.cursor()
    cursor.execute('''
        SELECT AVG(mid_salary) AS median FROM (
            SELECT salary as mid_salary
            FROM salaries
            ORDER BY salary
            LIMIT (
                SELECT IIF(parity = 0, 2, 1) FROM
                (
                    SELECT COUNT(*) % 2 AS parity FROM salaries
                )
            )
            OFFSET (
                SELECT IIF(parity = 0, mid_num, mid_num + 1) FROM
                (
                    SELECT
                        COUNT(*) % 2 AS parity,
                        CAST(COUNT(salary) / 2 AS INT) AS mid_num
                    FROM salaries
                )
            )
        )
    ''')
    result: Any = cursor.fetchall()[0][0]
    return f'Медианная зарплата по острову N - {result}'


def social_inequality(connect: Connection) -> str:
    """
    Функция расчета социального неравенства F, определяемого как F = T/K, где T — суммарный доход 10% самых обеспеченных
     жителей острова N, K — суммарный доход остальных 90% людей.
    :param connect: - Any - подключение к БД;
    :return: str - возвращает ответ в процентах
    """
    cursor: Cursor = connect.cursor()
    cursor.execute('''
        SELECT 100 * ROUND(T * 1.0 / (total - T), 4) AS result FROM (
            SELECT (
                SELECT SUM(salary) FROM (
                    SELECT salary FROM salaries
                    ORDER BY salary DESC
                    LIMIT (
                        SELECT
                            CAST(0.1 * (SELECT COUNT(salary) FROM salaries) AS INT)
                        FROM salaries
                    )
                )
            ) AS T,
            (
                SELECT SUM(salary) FROM salaries
            ) AS total
        )
    ''')
    result: Any = cursor.fetchall()[0][0]
    return f'Число социального неравенства по острову N - {result}'


if __name__ == '__main__':
    with sqlite3.connect('hw_4_database.db') as conn:
        print(poor(conn))
        print(average_salary(conn))
        print(median_salary(conn))
        print(social_inequality(conn))
