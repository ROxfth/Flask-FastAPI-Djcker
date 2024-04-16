import unittest

from homework.hw4.person import Person


class TestPerson(unittest.TestCase):
    def setUp(self) -> None:
        self.human: Person = Person(name='Иван', year_of_birth=1988, address='Москва, ул. Ленина 7-77')

    def test_get_age(self):
        """Тестирование получения возраста."""
        self.assertTrue(self.human.get_age())

    def test_get_name(self):
        """Тестирование получения имени."""
        self.assertTrue(self.human.get_name())

    def test_set_name(self):
        """Тестирование изменения имени и проверка не верного написания имени."""
        self.human.set_name('Инна')
        self.assertEqual(self.human.get_name(), 'Инна')
        with self.assertRaises(TypeError):
            self.human.set_name(456)

    def test_set_address(self):
        """Тестирование изменения адреса и проверка не верного написания адреса."""
        self.human.set_address('Лондон, ул. Ленина 7-77')
        self.assertEqual(self.human.get_address(), 'Лондон, ул. Ленина 7-77')
        with self.assertRaises(TypeError):
            self.human.set_name(1346214572567)

    def test_get_address(self):
        """Тестирование получения адреса."""
        self.assertTrue(self.human.get_address())

    def test_is_homeless(self):
        """Тестирование на бездомного."""
        self.assertFalse(self.human.is_homeless())
        self.human.set_address('')
        self.assertTrue(self.human.is_homeless())
