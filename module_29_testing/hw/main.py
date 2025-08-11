from models import Client, Parking, ClientParking, db
from datetime import datetime
from flask import Flask, jsonify, request, abort

app: Flask = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///parking.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route('/clients', methods=['GET'])
def get_clients():
    """Список всех клиентов."""
    clients: list = Client.query.all()
    return jsonify([{
        'id': c.id,
        'name': c.name,
        'surname': c.surname,
        'credit_card': c.credit_card,
        'car_number': c.car_number
    } for c in clients]), 200


@app.route('/clients/<int:client_id>', methods=['GET'])
def get_client(client_id):
    """Информация клиента по ID."""
    with app.app_context():
        client = db.session.get(Client, client_id)
        if not client:
            abort(404)
        return jsonify({
            'id': client.id,
            'name': client.name,
            'surname': client.surname,
            'credit_card': client.credit_card,
            'car_number': client.car_number
        }), 200


@app.route('/clients', methods=['POST'])
def create_client():
    """Создание нового клиента."""
    data: dict = request.get_json()
    client: Client = Client(
        name=data['name'],
        surname=data['surname'],
        credit_card=data.get('credit_card'),
        car_number=data.get('car_number')
    )
    db.session.add(client)
    db.session.commit()
    return jsonify({'id': client.id}), 201


@app.route('/parkings', methods=['POST'])
def create_parking():
    """Создание новой парковочной зоны."""
    data: dict = request.get_json()
    parking: Parking = Parking(
        address=data['address'],
        opened=data.get('opened', True),
        count_places=data['count_places'],
        count_available_places=data['count_places']
    )
    db.session.add(parking)
    db.session.commit()
    return jsonify({'id': parking.id}), 201


@app.route('/client_parkings', methods=['POST'])
def enter_parking():
    """
    Заезд на парковку (проверяет, открыта ли парковка, количество свободных мест на парковке уменьшается,
    фиксируется дата заезда).
    """
    data: dict = request.get_json()
    with app.app_context():
        client = db.session.get(Client, data['client_id'])
        parking = db.session.get(Parking, data['parking_id'])
        if not client or not parking:
            abort(404)

        if not parking.opened:
            return jsonify({'error': 'Парковка закрыта.'}), 400
        if parking.count_available_places <= 0:
            return jsonify({'error': 'Нет свободных мест.'}), 400

        client_parking: ClientParking = ClientParking(
            client_id=data['client_id'],
            parking_id=data['parking_id'],
            time_in=datetime.utcnow()
        )
        parking.count_available_places -= 1
        db.session.add(client_parking)
        db.session.commit()
        return jsonify({'id': client_parking.id}), 201


@app.route('/client_parkings', methods=['DELETE'])
def exit_parking():
    """Выезд с парковки (количество свободных мест увеличивается, фиксируется время выезда). """
    data: dict = request.get_json()
    with app.app_context():
        client = db.session.get(Client, data['client_id'])
        parking = db.session.get(Parking, data['parking_id'])
        if not client or not parking:
            abort(404)

        if not client.credit_card:
            return jsonify({'error': 'Кредитная карта не привязана.'}), 400

        client_parking = db.session.query(ClientParking).filter_by(
            client_id=data['client_id'],
            parking_id=data['parking_id'],
            time_out=None
        ).first()
        if not client_parking:
            abort(404)

        client_parking.time_out = datetime.utcnow()
        if client_parking.time_out < client_parking.time_in:
            return jsonify({'error': 'Время выезда с парковки не может быть раньше времени въезда на парковку.'}), 400

        parking.count_available_places += 1
        db.session.commit()
        return jsonify({'message': 'Выезд с парковки зафиксирован.'}), 200


if __name__ == '__main__':
    app.run(debug=True)
