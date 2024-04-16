from datetime import datetime

from flask import Flask

app: Flask = Flask(__name__)

GREETINGS: tuple = (
    'Хорошего понедельника',
    'Хорошего вторника',
    'Хорошей среды',
    'Хорошего четверга',
    'Хорошей пятницы',
    'Хорошей субботы',
    'Хорошего воскресенья'
)


@app.route('/hello-world/<name>')
def hello_world(name: str) -> str:
    """Ендпоинт возвращающий имя и день недели."""
    if name in GREETINGS:
        raise ValueError(f'Недопустимое имя {name}.')
    weekday: int = datetime.today().weekday()
    greeting: str = GREETINGS[weekday]
    return f'Привет, {name}. {greeting}!'


if __name__ == '__main__':
    app.run(debug=True)
