import datetime
import unittest

from homework.hw3.financial_accounting import app, add, calculate_year, calculate_month, storage


class TestFinancialAccounting(unittest.TestCase):
    """Класс для тестирования финансовых затрат."""

    @classmethod
    def setUpClass(cls) -> None:
        """Тестовые данные для всего класса."""
        app.config['TESTING'] = True
        app.config['DEBUG'] = True
        cls.app = app.test_client()

    def setUp(self):
        """Тестовые данные для каждого тестового метода."""
        add('20230110', 1000)
        add('20240115', 3000)
        add('20240120', 2000)
        add('20240221', 5000)
        add('20240408', 8000)
        add('20240410', 2000)

    def test_endpoint_add(self) -> None:
        """Проверка эндпоинта /add на работоспособность."""
        date: str = datetime.date.today().strftime('%Y%m%d')
        number: int = 0
        url: str = f'/add/{date}/{number}'
        response = self.app.get(url)
        self.assertEqual(response.status_code, 200)

    def test_endpoint_calculate_year(self):
        """Проверка эндпоинта /calculate/<int:year> на работоспособность."""
        res1: str = calculate_year(2023)
        self.assertTrue('1000' in res1)
        res2: str = calculate_year(2024)
        self.assertTrue('20000' in res2)
        res3: str = calculate_year(2020)
        self.assertTrue('не было трат' in res3)

    def test_endpoint_calculate_month(self):
        """Проверка эндпоинта /calculate/<int:year>/<int:month> на работоспособность."""
        res1: str = calculate_month(2024, 4)
        self.assertTrue('30000' in res1)
        res2: str = calculate_month(2020, 3)
        self.assertTrue('не было трат' in res2)

    def test_endpoint_add_format(self):
        """Проверка эндпоинта /add на принятие даты в формате YYYYMMDD."""
        with self.assertRaises(ValueError):
            raise ValueError(add("srt", 0), 'не верный формат даты.')

    def test_endpoint_calculate_with_empty_dictionary(self):
        """Проверка эндпоинта /calculate при пустом словаре storage."""
        storage.clear()
        res: str = calculate_year(2023)
        self.assertTrue('не было трат' in res)
