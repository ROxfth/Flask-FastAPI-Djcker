import csv
import sqlite3

sql_request: str = """
DELETE 
    FROM table_fees
    WHERE truck_number = ? 
        AND timestamp = ?;
"""


def delete_wrong_fees(c: sqlite3.Cursor, wrong_fees_file: str) -> None:
    """
    Функция, которая по названию CSV-файла с данными об ошибочных штрафах удалит записи о них из таблицы table_fees.
    :param c: sqlite3.Cursor - курсор
    :param wrong_fees_file: str - список из дат и номеров автомобилей ошибочных штрафов
    """
    with open(wrong_fees_file) as csv_file:
        csv_reader = csv.reader(csv_file)
        next(csv_reader)

        for row in csv_reader:
            car_number, timestamp = row
            c.execute(sql_request, (car_number, timestamp))
            print(f'Из БД был удален авто с номером - {car_number}, дата ошибочной регистрации снимка - {timestamp}')


if __name__ == '__main__':
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        delete_wrong_fees(cursor, '../wrong_fees.csv')
        conn.commit()
