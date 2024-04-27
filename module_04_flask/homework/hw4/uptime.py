"""
Напишите GET-эндпоинт /uptime, который в ответ на запрос будет выводить строку вида f"Current uptime is {UPTIME}",
где UPTIME — uptime системы (показатель того, как долго текущая система не перезагружалась).

Сделать это можно с помощью команды uptime.
"""
import subprocess

from flask import Flask

app: Flask = Flask(__name__)


@app.route('/uptime', methods=['GET'])
def uptime() -> str:
    """
    Ендпоинт /uptime для определения времени работы системы от перезагрузки.

    :return: str = время работы от последней перезагрузки ПК.
    """
    result: list[bytes] = subprocess.run(['uptime'], stdout=subprocess.PIPE).stdout.split()
    return f'Current uptime is {result[2][:4].decode("utf-8").rstrip(",")}'


if __name__ == '__main__':
    app.run(debug=True)
