from factory import LazyAttribute, Sequence
from models import Client, Parking, db
from factory.alchemy import SQLAlchemyModelFactory
from faker import Faker

faker: Faker = Faker()


class ClientFactory(SQLAlchemyModelFactory):
    """Фабрика для создания тестовых клиентов."""
    class Meta:
        model = Client
        sqlalchemy_session = db.session

    id = Sequence(lambda n: n + 1)
    name = LazyAttribute(lambda _: faker.first_name())
    surname = LazyAttribute(lambda _: faker.last_name())
    credit_card = LazyAttribute(lambda _: faker.credit_card_number() if faker.pybool() else None)
    car_number = LazyAttribute(lambda _: faker.license_plate())


class ParkingFactory(SQLAlchemyModelFactory):
    """Фабрика для создания тестовых парковок."""
    class Meta:
        model = Parking
        sqlalchemy_session = db.session

    id = Sequence(lambda n: n + 1)
    address = LazyAttribute(lambda _: faker.address())
    opened = LazyAttribute(lambda _: faker.pybool())
    count_places = LazyAttribute(lambda _: faker.random_int(min=5, max=50))
    count_available_places = LazyAttribute(lambda o: o.count_places)
