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


def get_rooms(guests: int = 0) -> list[dict]:
    room = filling_data()
    with sqlite3.connect('api.db') as conn:
        cursor = conn.cursor()
        if guests > 0:
            cursor.execute(
                """
                SELECT table_rooms.roomId, floor, guestNum, beds, price, table_rooms.date_in, table_rooms.date_out
                FROM table_rooms
                LEFT JOIN booking_rooms ON booking_rooms.roomId = table_rooms.roomId
                WHERE booking_rooms.roomId IS NULL AND guestNum = ?
                """,
                (guests,)
            )
        else:
            cursor.execute(
                """
                SELECT table_rooms.roomId, floor, guestNum, beds, price, table_rooms.date_in, table_rooms.date_out
                FROM table_rooms
                LEFT JOIN booking_rooms ON booking_rooms.roomId = table_rooms.roomId
                WHERE booking_rooms.roomId IS NULL
                """
            )
        return [room(*row) for row in cursor.fetchall()]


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
