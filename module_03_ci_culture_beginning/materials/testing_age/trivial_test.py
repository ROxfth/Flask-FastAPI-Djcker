import unittest
from materials.testing_age.social_age import get_social_status


def check_if_can_get_child_status():
    age: int = 8
    expected_res: str = 'ребенок'
    function_res: str = get_social_status(age)
    if expected_res == function_res:
        print('It works(Это работает)')
    else:
        print("It doesn't works(Это не работает)")


def test_cannon_pass_str_as_age(self):
    age = 'old'
    with self.assertRaises(ValueError):  # assertRaises(ValueError) - значит, что если передать в ф-ю строку, то получим исклбчение ValueError
        get_social_status(age)


if __name__ == '__main__':
    check_if_can_get_child_status()

