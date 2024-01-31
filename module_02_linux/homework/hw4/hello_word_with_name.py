"""
Реализуйте endpoint /hello-world/<имя>, который возвращает строку «Привет, <имя>. Хорошей пятницы!».
Вместо хорошей пятницы endpoint должен уметь желать хорошего дня недели в целом, на русском языке.

Пример запроса, сделанного в субботу:

/hello-world/Саша  →  Привет, Саша. Хорошей субботы!
"""

import datetime

from flask import Flask

app: Flask = Flask(__name__)


@app.route('/hello-world/<username>')
def hello_world(username: str) -> str:
    """
    Endpoint /hello-world/<имя>, который возвращает строку «Привет, <имя>. Хорошей пятницы!»

    :param username: Имя
    :return: Возвращает строку «Привет, <имя>. Хорошей пятницы!
    """

    weekday_name: list[str] = [
        'Хорошего понедельника', 'Хорошего вторника', 'Хорошей среды', 'Хорошего четверга', 'Хорошей пятницы',
        'Хорошей субботы', 'Хорошего воскресенья'
    ]
    day: int = datetime.datetime.today().weekday()
    return f'Привет, {username}. {weekday_name[day]}!'


if __name__ == '__main__':
    app.run(debug=True)
