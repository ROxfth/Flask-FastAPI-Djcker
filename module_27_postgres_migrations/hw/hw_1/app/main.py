from flask import Flask, jsonify
from models import User
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

app = Flask(__name__)

engine = create_engine('postgresql+psycopg2://admin:admin@postgres_container:5432/my_postgres_db', echo=True)


@app.route('/hello')
def hello():
    """Вызова сообщения Hello World!"""
    return jsonify({'message': 'Hello World!'})


@app.route('/users')
def get_users():
    """Получение всех пользователей из таблицы users."""
    with Session(engine) as session:
        result = session.scalars(select(User))
        users = result.fetchall()
        return [user.to_json() for user in users]
