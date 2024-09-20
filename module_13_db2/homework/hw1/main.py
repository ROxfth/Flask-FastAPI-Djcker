import sqlite3

sql_request: str = """
SELECT COUNT(DISTINCT strftime('%Y-%m-%dT%H', timestamp))
    FROM table_truck_with_vaccine
    WHERE truck_number = ?
        AND temperature_in_celsius NOT BETWEEN 16 AND 20;
"""


def check_if_vaccine_has_spoiled(c: sqlite3.Cursor, truck_number: str) -> bool:
    """
    Определение по номеру грузовика испортилась ли вакцина.
    :param c: sqlite3.Cursor - курсор
    :param truck_number: str - номер грузовика
    :return: bool - вакцина испортилась или нет
    """
    c.execute(sql_request, (truck_number,))
    result: bool = c.fetchone()[0] >= 3
    return result


if __name__ == '__main__':
    truck_number: str = input('Введите номер грузовика: ')
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        spoiled: bool = check_if_vaccine_has_spoiled(cursor, truck_number)
        print('Испортилась' if spoiled else 'Не испортилась')
        conn.commit()
