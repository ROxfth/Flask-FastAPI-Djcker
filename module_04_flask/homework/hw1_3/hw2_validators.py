"""
Довольно неудобно использовать встроенный валидатор NumberRange для ограничения числа по его длине.
Создадим свой для поля phone. Создайте валидатор обоими способами.
Валидатор должен принимать на вход параметры min и max — минимальная и максимальная длина,
а также опциональный параметр message (см. рекомендации к предыдущему заданию).
"""
from typing import Any, Optional

from flask_wtf import FlaskForm
from wtforms import Field
from wtforms.validators import ValidationError


def number_length(minimum: int, maximum: int, message: Optional[str] = None) -> Any:
    """Функция проверки номера телефона на валидность."""
    def _number_length(form: FlaskForm, field: Field):
        if field.data is not None:
            if not (minimum <= len(str(field.data)) <= maximum):
                raise ValidationError(message=message or 'Телефон введен не верно.')
            return field.data
        raise ValidationError(message=str(form.errors))
    return _number_length


class NumberLength:
    """Класс проверки номера телефона на валидность."""
    def __init__(self, minimum: int, maximum: int, message: Optional[str] = None):
        """Метод инициализации данных."""
        self.minimum = minimum
        self.maximum = maximum
        self.message = message

    def __call__(self, form: FlaskForm, field: Field):
        """Метод проверки номера телефона на валидность."""
        if field.data is not None:
            if not (self.minimum <= len(str(field.data)) <= self.maximum):
                raise ValidationError(message=self.message or 'Телефон введен не верно.')
            return field.data
        raise ValidationError(message=str(form.errors))
