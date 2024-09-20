import random
import sqlite3


def add_10_records_to_table_warehouse(cursor: sqlite3.Cursor) -> None:
    """Добавляет 10 записей в таблицу table_warehouse."""

    for _ in range(10):
        name = random.choice(['Курага', 'Чернослив', 'Изюм', 'Фисташки', 'Арахис'])
        description = random.choice(['Прошлого сезона', 'Этого сезона', 'Из предгорья кавказа', 'Наисвежайшие'])
        amount = random.randint(1, 300) * 100

        cursor.execute("""
            INSERT INTO table_warehouse (name, description, amount)
            VALUES (?, ?, ?)
            """, (name, description, amount,))


if __name__ == '__main__':
    with sqlite3.connect('practise.db') as conn:
        cursor = conn.cursor()
        add_10_records_to_table_warehouse(cursor)
        conn.commit()
