import unittest

from materials.previous_hw_test.max_number_app import app


class TestMaxNumberApp(unittest.TestCase):
    def setUp(self):  # метод setUp переводит приложение в режим тестирования
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        self.app = app.test_client()
        self.base_url = '/max_number/'

    def test_can_get_correct_max_number_in_series_of_two(self):
        numbers = 1, 2
        url = self.base_url + '/'.join(str(i) for i in numbers)
        response = self.app.get(url)  # что бы выполнить запрос на эндпоинт, нужно вызвать app.get(и передать туда url)
        response_text = response.data.decode()
        correct_answer_str = f'<i>{max(numbers)}</i>'
        self.assertTrue(correct_answer_str in response_text)  # метод assertTrue он принимает выражение проверяет истинный он или нет

    def test_can_get_correct_max_number_in_series(self):
        numbers = '1', 45
        url = self.base_url + '/'.join(str(i) for i in numbers)
        response = self.app.get(url)
        response_text = response.data.decode()
        correct_answer_str = f'<i>{max(numbers)}</i>'
        self.assertTrue(correct_answer_str in response_text)
