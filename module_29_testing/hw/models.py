from typing import Any
from flask_sqlalchemy import SQLAlchemy

db: SQLAlchemy = SQLAlchemy()


class Client(db.Model):
    """Модель клиента для хранения данных о пользователях парковки."""
    __tablename__ = 'client'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    surname = db.Column(db.String(50), nullable=False)
    credit_card = db.Column(db.String(50))
    car_number = db.Column(db.String(10))

    # Связь с таблицей client_parking
    parkings = db.relationship('ClientParking', backref='client', lazy=True)

    def __repr__(self):
        """Вывод информации о клиенте."""
        return f'<Клиент {self.name} {self.surname}>'

    def to_json(self) -> dict[str, Any]:
        """Преобразование объекта в словарь."""
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


class Parking(db.Model):
    """Модель парковки для хранения данных о парковочных зонах."""
    __tablename__ = 'parking'

    id = db.Column(db.Integer, primary_key=True)
    address = db.Column(db.String(100), nullable=False)
    opened = db.Column(db.Boolean, default=False)
    count_places = db.Column(db.Integer, nullable=False)
    count_available_places = db.Column(db.Integer, nullable=False)

    # Связь с таблицей client_parking
    clients = db.relationship('ClientParking', backref='parking', lazy=True)

    def __repr__(self):
        """Вывод информации о парковке."""
        return f'<Парковка №{self.address}>'

    def to_json(self) -> dict[str, Any]:
        """Преобразование объекта в словарь."""
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


class ClientParking(db.Model):
    """Модель въезда-выезда клиента на парковку."""
    __tablename__ = 'client_parking'

    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('client.id'))
    parking_id = db.Column(db.Integer, db.ForeignKey('parking.id'))
    time_in = db.Column(db.DateTime)
    time_out = db.Column(db.DateTime)

    __table_args__ = (db.UniqueConstraint('client_id', 'parking_id', name='unique_client_parking'),)

    def __repr__(self):
        """Вывод информации о клиенте на парковке."""
        return f'<Клиент={self.client_id} парковка={self.parking_id}>'

    def to_json(self) -> dict[str, Any]:
        """Преобразование объекта в словарь."""
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}
