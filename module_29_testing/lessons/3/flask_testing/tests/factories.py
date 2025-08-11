# factory boy - создана для замены фикстур(fixture)

import factory
import factory.fuzzy as fuzzy
import random

from flask_testing.main.app import db
from flask_testing.main.models import User, Product


class UserFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = User
        sqlalchemy_session = db.session

    name = factory.Faker('first_name')
    surname = factory.Faker('last_name')
    # пакет Faker - создает фиктивные данные для нас
    email = factory.LazyAttribute(lambda o: '%s@example.org' % o.name)
    # LazyAttribute(lambda o: '%s@example.org' % o.name) - случайно генерирует email, добавляя имя к s@example.org


class ProductFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Product
        sqlalchemy_session = db.session

    title = fuzzy.FuzzyText(prefix='Продукт ')
    # FuzzyText - случайно сгенерированный текст начинается с 'Продукт '
    price = factory.LazyAttribute(lambda x: random.randrange(0, 10000))
    # LazyAttribute - аналогичный
    user = factory.SubFactory(UserFactory)
    # SubFactory - аналог Главный ключ в SQL, связывает Factory, при заполнении ProductFactory, будет заполняться и пользователь
