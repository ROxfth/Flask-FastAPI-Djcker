from tests.factories import ClientFactory, ParkingFactory
from models import Client, Parking


def test_create_client_with_factory(client, db_session) -> None:
    """Проверяет создание клиента с использованием ClientFactory."""
    client_data = ClientFactory.build()
    response = client.post('/clients', json={
        'name': client_data.name,
        'surname': client_data.surname,
        'credit_card': client_data.credit_card,
        'car_number': client_data.car_number
    })
    assert response.status_code == 201
    assert response.json['id'] is not None
    assert db_session.session.query(Client).count() == 2


def test_create_parking_with_factory(client, db_session) -> None:
    """Проверяет создание парковки с использованием ParkingFactory."""
    parking_data = ParkingFactory.build()
    response = client.post('/parkings', json={
        'address': parking_data.address,
        'opened': parking_data.opened,
        'count_places': parking_data.count_places
    })
    assert response.status_code == 201
    assert response.json['id'] is not None
    assert db_session.session.query(Parking).count() == 2
