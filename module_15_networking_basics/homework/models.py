import sqlite3
import random


def filling_data() -> list[dict]:
    """
    Список свободных комнат.
    :return: list[dict] - список комнат
    """
    data: list[dict] = []
    for _ in range(5):
        data.append({
            'floor': random.randint(1, 3),
            'guestNum': random.randint(1, 2),
            'beds': random.randint(1, 2),
            'price': random.randint(10, 50) * 100,
        })
    return data


def init_db(rooms) -> None:
    """ Создание базы данных table_rooms.db """
    with sqlite3.connect('hotel_rooms.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.executescript("""
            CREATE TABLE IF NOT EXISTS table_rooms (
                roomId INTEGER PRIMARY KEY AUTOINCREMENT, 
                floor INTEGER NOT NULL, 
                guestNum INTEGER NOT NULL,
                beds INTEGER NOT NULL,      
                price INTEGER NOT NULL
                );
            CREATE TABLE IF NOT EXISTS booking_rooms (
                roomId INTEGER PRIMARY KEY AUTOINCREMENT, 
                floor INTEGER NOT NULL, 
                guestNum INTEGER NOT NULL,
                beds INTEGER NOT NULL,      
                price INTEGER NOT NULL
                );
            """)

        cursor.executemany("""
            INSERT INTO table_rooms (roomId, floor, guestNum, beds, price)
                VALUES (NULL, ?, ?, ?, ?);
            """, [
               (room['floor'], room['guestNum'], room['beds'], room['price'])
               for room in rooms
               ]
        )
