from unittest import TestCase
from materials.models.models_students import Student


class StudentTestCase(TestCase):
    def setUp(self):
        """
        Перед запуском каждого теста заново создаём экземпляр студента, который можно будет использовать в тестах.
        """
        self.student = Student()

    def test_default_name_is_none(self):
        """Студент без имени по умолчанию."""
        self.asserIsNone(self.student.name)  # проверяет, что значение переменной равно None.

    def test_set_invalid_age(self):
        """Студент с неверным возрастом."""
        with self.assertRaises(ValueError):
            self.student.set_age(-100)
