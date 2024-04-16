from unittest import TestCase
from materials.models.models_students import Student


class StudentTestCase(TestCase):
    """В каждом тесте создаём экземпляр студента."""
    def test_default_name_is_none(self):
        """Студент без имени."""
        student = Student()
        self.assertIsNone(student.name)

    def test_set_invalid_age(self):
        """Студент с неверным возрастом."""
        student = Student()
        with self.assertRaises(ValueError):
            student.set_age(-100)
