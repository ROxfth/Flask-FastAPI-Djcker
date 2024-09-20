import sqlite3

sql_request: str = """
SELECT COUNT(*)
    FROM `table_kotlin`
    WHERE wind >= 33
"""


def kotlin_count(c: sqlite3.Cursor) -> int:
    """
    Подсчитывает количество ураганных дней над островом Котлин.
    :param c: sqlite3.Cursor - курсор
    :return: int - количество ураганных дней
    """
    c.execute(sql_request)
    request_result: int
    request_result, *_ = c.fetchone()

    return request_result


if __name__ == '__main__':
    with sqlite3.connect('practise.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        count: int = kotlin_count(cursor)
        print(f'Количество ураганных дней - {count}')
