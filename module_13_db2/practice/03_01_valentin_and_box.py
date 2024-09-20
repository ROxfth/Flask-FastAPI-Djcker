import sqlite3
from typing import List

defeated_enemies = [
    "Иванов Э.",
    "Петров Г.",
    "Левченко Л.",
    "Михайлов М.",
    "Яковлев Я",
    "Кузнецов К.",
]

sql_request: str = """
            DELETE FROM 'table_enemies'
                WHERE name = ?;
            """


def remove_all_defeated_enemies(c: sqlite3.Cursor, def_enemies: List[str]) -> None:
    """
    Удаляет из таблицы всех побежденных врагов.
    :param c: sqlite3.Cursor - курсор
    :param def_enemies: List[str] - список имен побежденных врагов
    """
    for enemy in def_enemies:
        c.execute(sql_request, (enemy,))


if __name__ == "__main__":
    with sqlite3.connect("practise.db") as conn:
        cursor = conn.cursor()
        remove_all_defeated_enemies(cursor, defeated_enemies)
        conn.commit()
