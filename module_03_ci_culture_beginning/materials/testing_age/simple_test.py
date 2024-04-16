from materials.testing_age.social_age import get_social_status


def check_if_can_get_child_status():
    age: int = 8
    expected_res: str = 'ребенок'
    function_res: str = get_social_status(age)
    assert expected_res == function_res, 'Not matched(Не соответствует)'


def check_if_can_get_adult_status():
    age: int = 33
    expected_res: str = 'взрослый'
    function_res: str = get_social_status(age)
    assert expected_res == function_res, 'Not matched(Не соответствует)'


if __name__ == '__main__':
    check_if_can_get_child_status()
    check_if_can_get_adult_status()
