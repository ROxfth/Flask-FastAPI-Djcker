import datetime
import sqlite3

create_table_sql: str = """
CREATE TABLE IF NOT EXISTS table_birds (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name_bird TEXT NOT NULL,
    count_bird TEXT NOT NULL,
    right_now TEXT NOT NULL, 
);
"""

add_bird_sql: str = """
INSERT INTO table_birds (name_bird, count_bird, right_now) 
VALUES (?, ?, ?);
"""

check_bird_sql: str = """
SELECT EXISTS(
    SELECT * 
        FROM table_birds 
        WHERE name_bird = ?
    );"""


def log_bird(curs: sqlite3.Cursor, bird_name: str, cnt: int, date_time: str, ) -> None:
    """
    Добавление новой птицы в БД.
    :param curs: sqlite3.Cursor - курсор
    :param bird_name: str - название птицы
    :param cnt: str - количество птицы
    :param date_time: str - дата наблюдения
    :return:
    """
    curs.execute(add_bird_sql, (bird_name, cnt, date_time))
    print(f'Птица - {bird_name} добавлена - {date_time} в количестве {cnt} штук.')


def check_if_such_bird_already_seen(c: sqlite3.Cursor, bird_name: str) -> bool:
    """
    Уже существующие птицы в БД.
    :param c: sqlite3.Cursor - курсор
    :param bird_name: str - название птицы
    :return: bool - птица уже существует в БД или нет
    """
    c.execute(create_table_sql, bird_name)
    result = c.fetchone()[0]
    return result


if __name__ == '__main__':
    print('Программа помощи ЮНатам v0.1')
    name: str = input('Пожалуйста введите имя птицы\n> ')
    count_str: str = input('Сколько птиц вы увидели?\n> ')
    count: int = int(count_str)
    right_now: str = datetime.datetime.utcnow().isoformat()

    with sqlite3.connect('../homework.db') as connection:
        cursor: sqlite3.Cursor = connection.cursor()
        cursor.execute(create_table_sql)

        log_bird(cursor, name, count, right_now)

        if check_if_such_bird_already_seen(cursor, name):
            print('Такую птицу мы уже наблюдали!')
