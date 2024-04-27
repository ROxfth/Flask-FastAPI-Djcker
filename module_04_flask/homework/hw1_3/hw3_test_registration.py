"""
Для каждого поля и валидатора в эндпоинте /registration напишите юнит-тест,
который проверит корректность работы валидатора. Таким образом, нужно проверить, что существуют наборы данных,
которые проходят валидацию, и такие, которые валидацию не проходят.
"""

import unittest

from flask.testing import FlaskClient

from hw1_registration import app


class TestRegistration(unittest.TestCase):
    """Класс для тестирования эндпоинта /registration."""
    def setUp(self) -> None:
        app.config['WTF_CSRF_ENABLED'] = False
        self.app: FlaskClient = app.test_client()
        self.email: str = 'w3erw3fr@awa.su'
        self.phone: int = 9844166580
        self.name: str = 'Петров Петя'
        self.address: str = 'Москва Ленина 7'
        self.index: int = 187110
        self.comment: str = 'вход со двора'

    def test_valid_email_phone_name_address_index_comment(self):
        """Тестирование валидности всех значений."""
        response = self.app.post(
            '/registration', data={
                'email': self.email, 'phone': self.phone,
                'name': self.name, 'address': self.address,
                'index': self.index, 'comment': self.comment
            }
        )
        self.assertEqual(response.status_code, 200)

    def test_invalid_email(self):
        """Тестирование неверного ввода email."""
        response = self.app.post(
            '/registration', data={
                'email': 'w3erw3frawa.su', 'phone': self.phone,
                'name': self.name, 'address': self.address,
                'index': self.index, 'comment': self.comment
            }
        )
        self.assertEqual(response.status_code, 400)

    def test_invalid_phone(self):
        """Тестирование не верного ввода номера телефона."""
        response = self.app.post(
            '/registration', data={
                'email': self.email, 'phone': 898441665806565,
                'name': self.name, 'address': self.address,
                'index': self.index, 'comment': self.comment
            }
        )
        self.assertEqual(response.status_code, 400)

    def test_invalid_name(self):
        """Тестирование не верного ввода имени."""
        response = self.app.post(
            '/registration', data={
                'email': self.email, 'phone': self.phone,
                'name': '', 'address': self.address,
                'index': self.index, 'comment': self.comment
            }
        )
        self.assertEqual(response.status_code, 400)

    def test_invalid_address(self):
        """Тестирование не верного ввода адреса."""
        response = self.app.post(
            '/registration', data={
                'email': self.email, 'phone': self.phone,
                'name': self.name, 'address': '',
                'index': self.index, 'comment': self.comment
            }
        )
        self.assertEqual(response.status_code, 400)

    def test_invalid_index(self):
        """Тестирование не верного ввода индекса."""
        response = self.app.post(
            '/registration', data={
                'email': self.email, 'phone': self.phone,
                'name': self.name, 'address': self.address,
                'index': 'index', 'comment': self.comment
            }
        )
        self.assertEqual(response.status_code, 400)


if __name__ == '__main__':
    unittest.main()
