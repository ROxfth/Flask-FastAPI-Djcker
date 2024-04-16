import unittest

from materials.testing_age.social_age import get_social_status


class TestSocialAge(unittest.TestCase):
    def test_can_get_child_age(self):
        age: int = 8
        expected_res: str = 'ребенок'
        function_res: str = get_social_status(age)
        self.assertEqual(expected_res, function_res)  # проверяет что expected_res=function_res

    def test_cannot_pass_str_as_age(self):
        age = 'old'
        with self.assertRaises(ValueError):  # assertRaises(ValueError) вызывает исключение
            get_social_status(age)

    def test_cannot_pass_negative_number_as_age(self):
        age: int = -20
        expected_res: str = 'Возраст не может быть меньше 0.'
        function_res: str = get_social_status(age)
        self.assertEqual(expected_res, function_res)

