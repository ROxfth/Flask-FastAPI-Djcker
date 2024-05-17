"""
Напишите эндпоинт, который принимает на вход код на Python (строка)
и тайм-аут в секундах (положительное число не больше 30).
Пользователю возвращается результат работы программы, а если время, отведённое на выполнение кода, истекло,
то процесс завершается, после чего отправляется сообщение о том, что исполнение кода не уложилось в данное время.
"""
import shlex
import subprocess

from flask import Flask
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField
from wtforms.validators import InputRequired, NumberRange

app = Flask(__name__)
app.secret_key = '1'


class CodeForm(FlaskForm):
    """Класс валидации полей вводов."""
    code: StringField = StringField(validators=[InputRequired(message='Поле не должно быть пустым.')])
    timeout: IntegerField = IntegerField(
        validators=[InputRequired(message='Должно быть от 1-й до 30 секунд.'), NumberRange(min=0, max=30)]
    )


def run_python_code_in_subprocess(code: str, timeout: int) -> tuple[str, str]:
    """
    Запуск кода
    :param code: - переданный код
    :param timeout: - тайм-аут в секундах
    :return: - строки воспроизведенного кода и ошибки
    """
    process: subprocess.Popen[bytes] = subprocess.Popen(
        ['python', '-c', code], stdout=subprocess.PIPE, stderr=subprocess.PIPE
    )
    out, err = process.communicate(timeout=timeout)
    return out.decode(), err.decode()


@app.route('/run_code', methods=['POST'])
def run_code() -> str | tuple[str, int]:
    """
    Endpoint /run_code
    :return: - результат работы endpoint
    """
    form = CodeForm()
    if form.validate_on_submit():
        code, timeout = form.code.data, form.timeout.data
        out, err = run_python_code_in_subprocess(code=code, timeout=timeout)
        return f'Out: {out}, err: {err}, timeout: {timeout} с.'
    return f'Ошибка {form.errors}', 400


if __name__ == '__main__':
    app.config['WTF_CSRF_ENABLED'] = False
    app.run(debug=True)
