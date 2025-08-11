import pytest
from models import Parking, ClientParking


@pytest.mark.parametrize('endpoint', ['/clients', '/clients/1'])
def test_get_methods(client, endpoint: str) -> None:
    """Проверяет, что GET-запросы возвращают код состояния 200."""
    response = client.get(endpoint)
    assert response.status_code == 200


def test_create_client(client) -> None:
    """Проверяет создание нового клиента."""
    response = client.post('/clients', json={
        'name': 'Пётр',
        'surname': 'Петров',
        'credit_card': '4321-8765-1234-5678',
        'car_number': 'В456ГД'
    })
    assert response.status_code == 201
    assert response.json['id'] is not None


def test_create_parking(client) -> None:
    """Проверяет создание новой парковочной зоны."""
    response = client.post('/parkings', json={
        'address': 'ул. Мира, 2',
        'opened': True,
        'count_places': 5
    })
    assert response.status_code == 201
    assert response.json['id'] is not None


@pytest.mark.parking
def test_enter_parking(client, db_session) -> None:
    """Проверяет въезд клиента на парковку."""
    response = client.post('/client_parkings', json={
        'client_id': 1,
        'parking_id': 1
    })
    assert response.status_code == 201
    parking = db_session.session.get(Parking, 1)
    assert parking.count_available_places == 9  # Было 10, стало 9


@pytest.mark.parking
def test_exit_parking(client, db_session) -> None:
    """Проверяет выезд клиента с парковки."""
    # Создаём запись о въезде
    client.post('/client_parkings', json={'client_id': 1, 'parking_id': 1})
    response = client.delete('/client_parkings', json={
        'client_id': 1,
        'parking_id': 1
    })
    assert response.status_code == 200
    parking = db_session.session.get(Parking, 1)
    assert parking.count_available_places == 10  # Место освободилось
    client_parking = db_session.session.query(ClientParking).filter_by(client_id=1, parking_id=1).first()
    assert client_parking.time_out is not None
