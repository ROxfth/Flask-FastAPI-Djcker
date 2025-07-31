import requests
import random
from typing import Any
from models import engine, session
from models import Base, Coffee, User
from sqlalchemy.sql import text


def init_db():
    """Инициализация базы данных."""
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    # Создание таблицы test_psql_table
    with engine.connect() as connection:
        connection.execute(text("""
                CREATE TABLE IF NOT EXISTS test_psql_table (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(50)
                )
            """))
        connection.commit()

    # Получение данных о кофе
    coffee_response: requests.Response = requests.get('https://dummyjson.com/products/search?q=coffee')
    coffee_data: Any = coffee_response.json()['products'][0]
    coffee_reviews: list = [review['comment'] for review in coffee_data.get('reviews', [])]

    coffee: Coffee = Coffee(
        title=coffee_data['title'],
        category=coffee_data['category'],
        description=coffee_data['description'],
        reviews=coffee_reviews
    )
    session.add(coffee)
    session.flush()

    # Получение данных о пользователях
    users_response: requests.Response = requests.get('https://dummyjson.com/users')
    users_data: Any = users_response.json()['users'][:10]

    for user_data in users_data:
        user = User(
            name=user_data['firstName'],
            has_sale=random.choice([True, False]),
            address={
                'street': user_data['address']['address'],
                'city': user_data['address']['city'],
                'country': user_data['address']['country']
            },
            coffee_id=coffee.id
        )
        session.add(user)

    session.commit()
