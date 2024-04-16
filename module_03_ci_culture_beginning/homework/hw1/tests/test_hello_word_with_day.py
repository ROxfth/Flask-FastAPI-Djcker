import datetime
import unittest

from freezegun import freeze_time

from homework.hw1.hello_word_with_day import app, GREETINGS

day_of_week: dict[int, str] = {
    0: 'Хорошего понедельника',
    1: 'Хорошего вторника',
    2: 'Хорошей среды',
    3: 'Хорошего четверга',
    4: 'Хорошей пятницы',
    5: 'Хорошей субботы',
    6: 'Хорошего воскресенья',
}


class TestHelloWord(unittest.TestCase):
    """Класс для тестирования ендпоинта hello_world."""
    def setUp(self) -> None:
        """Тестовые данные для каждого теста."""
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        self.app = app.test_client()
        self.base_url = '/hello-world/'

    @staticmethod
    def _get_weekday() -> str:
        """Геттер для получения дня недели."""
        return day_of_week[datetime.date.today().weekday()]

    def test_checking_correctness_returned_weekday(self) -> None:
        """Проверка корректности дня недели."""
        username: str = 'username'
        for day in range(20, 27):
            with self.subTest(day=day):
                with freeze_time(f'2024-03-{day}'):
                    weekday: str = self._get_weekday()
                    response = self.app.get(self.base_url + username)
                    response_text: str = response.data.decode()
                    self.assertTrue(weekday in response_text)

        with self.assertRaises(ValueError):
            self.app.get(self.base_url + GREETINGS[2])

