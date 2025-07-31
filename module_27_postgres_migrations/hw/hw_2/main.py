import requests
import random
from flask import Flask, jsonify, request
from init_db import init_db
from sqlalchemy import text
from models import session
from models import Coffee, User

app: Flask = Flask(__name__)

# Инициализация базы данных перед первым запросом
with app.app_context():
    init_db()


@app.route('/users', methods=['POST'])
def add_user():
    """
    Добавление нового пользователя с предпочтением по кофе.
    :return: - информация о новом пользователе с его предпочтением по кофе.
    """
    user_data = requests.get('https://dummyjson.com/users').json()['users'][0]
    coffee = session.query(Coffee).first()

    new_user = User(
        name=user_data['firstName'],
        has_sale=random.choice([True, False]),
        address={
            'street': user_data['address']['address'],
            'city': user_data['address']['city'],
            'country': user_data['address']['country']
        },
        coffee_id=coffee.id
    )
    session.add(new_user)
    session.commit()

    response: dict = new_user.to_json()
    response['coffee']: dict = coffee.to_json()
    return jsonify(response), 201


@app.route('/coffee/search', methods=['GET'])
def search_coffee():
    """
    Поиск кофе по названию с использованием полнотекстового поиска.
    :return: - информацию о кофе по его названию.
    """
    search_query: str = request.args.get('q', '')
    query = session.query(Coffee).filter(
        text("to_tsvector('english', title) @@ to_tsquery('english', :query)")
    ).params(query=search_query)
    coffees = query.all()
    return jsonify([coffee.to_json() for coffee in coffees])


@app.route('/coffee/reviews/unique', methods=['GET'])
def unique_reviews():
    """
    Получение уникальных отзывов о кофе.
    :return: - список уникальных комментариев к отзывам.
    """
    result: list = session.query(Coffee.reviews).all()
    unique_reviews: set = set()
    for reviews in result:
        if reviews[0]:
            unique_reviews.update(reviews[0])

    return jsonify(list(unique_reviews))


@app.route('/users/country', methods=['GET'])
def users_by_country():
    """
    Получение списка пользователей, проживающих в указанной стране.
    :return: - список пользователей, проживающих в стране.
    """
    country: str = request.args.get('country', '')
    users = session.query(User).filter(
        User.address.op('->>')('country') == country
    ).all()
    return jsonify([user.to_json() for user in users])


if __name__ == '__main__':
    app.run()
