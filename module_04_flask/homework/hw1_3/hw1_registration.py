"""
В эндпоинт /registration добавьте все валидаторы, о которых говорилось в последнем видео:

1) email (текст, обязательно для заполнения, валидация формата);
2) phone (число, обязательно для заполнения, длина — десять символов, только положительные числа);
3) name (текст, обязательно для заполнения);
4) address (текст, обязательно для заполнения);
5) index (только числа, обязательно для заполнения);
6) comment (текст, необязательно для заполнения).
"""
from typing import Any
from flask import Flask
from flask_wtf import FlaskForm
from wtforms import IntegerField, StringField
from wtforms.validators import Email, InputRequired, NumberRange
from hw2_validators import number_length, NumberLength

app: Flask = Flask(__name__)


class RegistrationForm(FlaskForm):
    """Класс валидации полей вводов."""
    email: StringField = StringField(validators=[InputRequired(), Email('Не корректный email.')])
    phone: IntegerField = IntegerField(validators=[InputRequired(), NumberLength(
        minimum=1000000000, maximum=9999999999, message='Телефон введен не верно.'
    )])
    name: StringField = StringField(validators=[InputRequired()])
    address: StringField = StringField(validators=[InputRequired()])
    index: IntegerField = IntegerField(validators=[InputRequired()])
    comment: StringField = StringField()


@app.route('/registration', methods=['POST'])
def registration() -> str | tuple[str, int]:
    """Функция проверки регистрации пользователя."""
    form = RegistrationForm()

    if form.validate_on_submit():
        email: Any = form.email.data
        phone: Any = form.phone.data
        name: Any = form.name.data
        address: Any = form.address.data
        index: Any = form.index.data
        comment: Any = form.comment.data
        return (
            f'Пользователь {name} успешно зарегистрирован\n'
            f'email {email}\n'
            f'Телефон {phone}\n'
            f'Адрес {address}\n'
            f'Индекс {index}\n'
            f'Комментарий: {comment}'
            )

    return f'Неверный ввод, {form.errors}', 400


if __name__ == '__main__':
    app.config['WTF_CSRF_ENABLED'] = False
    app.run(debug=True)
