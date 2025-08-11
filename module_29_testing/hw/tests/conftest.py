import pytest
from main import app
from models import Client, Parking, ClientParking, db


@pytest.fixture
def app_fixture():
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['TESTING'] = True

    with app.app_context():
        """Создание тестового Flask-приложения с базой данных в памяти."""
        db.create_all()
        # Тестовые данные
        client = Client(name='Иван', surname='Иванов', credit_card='1234-5678-9101-1123', car_number='А123БВ')
        parking = Parking(address='ул. Ленина, 1', opened=True, count_places=10, count_available_places=10)
        db.session.add(client)
        db.session.add(parking)
        db.session.commit()

        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app_fixture):
    """Создание тестового HTTP-клиент для приложения."""
    return app.test_client()


@pytest.fixture
def db_session(app_fixture):
    """Предоставление доступа к сессии базы данных для тестов."""
    with app.app_context():
        yield db
