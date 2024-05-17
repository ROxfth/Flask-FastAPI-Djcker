import time
import unittest
from urllib import response

from flask.testing import FlaskClient
from remote_execution import app


class TestRemoteExecution(unittest.TestCase):
    """Класс для тестирования эндпоинта /run_code."""
    def setUp(self) -> None:
        app.config['WTF_CSRF_ENABLED'] = False
        self.app: FlaskClient = app.test_client()
        self.code: str = "print('Hello world!')"
        self.timeout: int = 5

    def test_timeout(self):
        """Тест, что timeout ниже, чем время исполнения."""
        response = self.app.post('/run_code', data={'code': time.sleep(2), 'timeout': 1})
        self.assertEqual(response.status_code, 400)

    def test_invalid_data_in_form(self):
        """Тестирование некорректно введенных данных в форму."""
        response1 = self.app.post('/run_code', data={'code': '', 'timeout': 'sd'})
        response2 = self.app.post('/run_code', data={'code': self.code, 'timeout': 'sd'})
        response3 = self.app.post('/run_code', data={'code': self.code, 'timeout': -5})
        self.assertEqual(response1.status_code, 400)
        self.assertEqual(response2.status_code, 400)
        self.assertEqual(response3.status_code, 400)


if __name__ == '__main__':
    unittest.main()
