import pytest


@pytest.fixture  # fixture - ф-и которые запускаются перед каждым тестом. к кот. они применяются,
# fixture - исп. для подачи данных в тесты(соединение с БД, URL адреса, фласк приложения и тд)
def input_value() -> int:
    _input = 5
    return _input


@pytest.mark.math
def test_math_square(input_value: int):
    x = input_value
    assert x * x == 25


@pytest.mark.math
def test_math_division(input_value: int):
    x = input_value
    assert x // 2 == 2
