import logging
import sqlite3
from typing import Any

from flask import Flask, request, jsonify, make_response, Response
from models import (init_db, filling_data, get_rooms)

app: Flask = Flask(__name__)
app.config['WTF_CSRF_ENABLED'] = False

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@app.route('/add-room', methods=['POST'])
def add_room() -> tuple[Response, int]:
    """
    Добавление комнаты.
    :return: tuple[Response, int] - подтверждение о добавлении комнаты
    """
    logger.info(f'Начало работы /add-room.')
    data = request.get_json()
    logger.info(f'111  {data}')
    try:
        data: Any = request.json
        with sqlite3.connect('hotel_rooms.db') as conn:
            cursor: sqlite3.Cursor = conn.cursor()
            cursor.execute("""
            INSERT INTO table_rooms (floor, beds, guestNum, price)
                VALUES (?, ?, ?, ?);
            """, (data['floor'], data['guestNum'], data['beds'], data['price']))
        return jsonify(success=True), 200
    except Exception as ex:
        logger.error(f'Возникла ошибка - {ex}')
        return jsonify(error=f'Возникла ошибка - {ex}'), 404


@app.route('/room', methods=['GET', 'POST'])
def get_room() -> tuple[Response, int]:
    """
    Поиск всех свободных комнат, по заданным параметрам.
    :return: tuple[Response, int] - получение всех свободных комнат
    """
    logger.info(f'Начало работы /room.')
    try:
        # Получение всех комнат
        if request.method == 'GET':
            with sqlite3.connect('hotel_rooms.db') as conn:
                cursor: sqlite3.Cursor = conn.cursor()
                rooms: list = cursor.execute("SELECT * FROM table_rooms").fetchall()
                result: list[dict[str, Any]] = [
                    {'roomId': room[0], 'floor': room[1], 'guestNum': room[2], 'beds': room[3], 'price': room[4]}
                    for room in rooms
                ]
                logger.info(jsonify({'rooms': result}))
                return jsonify({'rooms': result}), 200

        # Получение всех комнат на 1-м этаже
        elif request.method == 'POST':
            with sqlite3.connect('hotel_rooms.db') as conn:
                cursor: sqlite3.Cursor = conn.cursor()
                rooms: list = cursor.execute("SELECT * FROM table_rooms WHERE floor = 1").fetchall()
                result: list[dict[str, Any]] = [
                    {'roomId': room[0], 'floor': room[1], 'guestNum': room[2], 'beds': room[3], 'price': room[4]}
                    for room in rooms
                ]
                logger.info(jsonify({'rooms': result}))
                return jsonify({'rooms': result}), 200
    except Exception as ex:
        logger.error(f'Возникла ошибка - {ex}')
        return jsonify(error=f'Возникла ошибка - {ex}'), 404


@app.route('/booking', methods=['GET', 'POST', 'DELETE'])
def booking() -> tuple[Response, int] | Response | str:
    """
    Бронирование номера, получение всех забронированных комнат, удаление забронированной комнаты
    :return: -> tuple[Response, int] | Response | str - получение нужных параметров
    """
    logger.info(f'Начало работы /booking.')
    print(request.args)
    try:
        # Добавление забронированной комнаты
        if request.method == 'POST':
            data: dict = request.get_json()
            room_id: Any = data.get('roomId')
            with sqlite3.connect('hotel_rooms.db') as conn:
                cursor: sqlite3.Cursor = conn.cursor()
                room = cursor.execute("SELECT * FROM table_rooms WHERE roomId = ?", (room_id,)).fetchone()
                if room is None:
                    return jsonify(errors='Комната не найдена.'), 409
                cursor.execute(
                    "INSERT INTO booking_rooms SELECT * FROM table_rooms WHERE roomId = ?", (room_id,)
                )
                cursor.execute("DELETE FROM table_rooms WHERE roomId = ?", (room_id,))
                response = make_response(jsonify(susses=True, booked_room={
                    'roomId': room[0], 'floor': room[1], 'guestNum': room[2], 'beds': room[3]
                }), 200)
                logger.info(response)
                return response

        # Получение всех забронированных комнат
        elif request.method == 'GET':
            with sqlite3.connect('hotel_rooms.db') as conn:
                cursor: sqlite3.Cursor = conn.cursor()
                rooms: list = cursor.execute("SELECT * FROM booking_rooms").fetchall()
                result: list[dict[str, Any]] = [
                    {'roomId': room[0], 'floor': room[1], 'guestNum': room[2], 'beds': room[3], 'price': room[4]}
                    for room in rooms
                ]
                logger.info(jsonify({'rooms': result}))
                return jsonify({'rooms': result}), 200

        # Удаление забронированной комнаты
        elif request.method == 'DELETE':
            room_id = request.args.get('roomId')
            with sqlite3.connect('hotel_rooms.db') as conn:
                cursor: sqlite3.Cursor = conn.cursor()
                _, floor, guest_num, beds, price = cursor.execute("SELECT * FROM booking_rooms").fetchone()

                cursor.execute("DELETE FROM booking_rooms WHERE roomId = ?", (room_id,))
                cursor.execute("""
                            INSERT INTO table_rooms (floor, beds, guestNum, price)
                                VALUES (?, ?, ?, ?);
                            """, (floor, guest_num, beds, price))
                return (f'Комната с ID - {room_id}, была снята из бронированных комнат(таблица - booking_rooms) и '
                        f'добавлена в свободные(таблица - table_rooms).')

    except Exception as ex:
        logger.error(f'Возникла ошибка - {ex}')
        return jsonify(error=f'Возникла ошибка - {ex}'), 409


if __name__ == '__main__':
    init_db(filling_data())
    app.run(debug=True)
