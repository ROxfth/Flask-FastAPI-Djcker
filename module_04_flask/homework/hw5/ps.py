"""
Напишите GET-эндпоинт /ps, который принимает на вход аргументы командной строки,
а возвращает результат работы команды ps с этими аргументами.
Входные значения эндпоинт должен принимать в виде списка через аргумент arg.

Например, для исполнения команды ps aux запрос будет следующим:

/ps?arg=a&arg=u&arg=x
"""

import shlex
import subprocess

from flask import Flask, request

app: Flask = Flask(__name__)


@app.route('/ps', methods=['GET'])
def ps() -> str:
    """
    Ендпоинт /ps, который принимает на вход аргументы командной строки.

    :return: str - результат работы команды ps с аргументами.
    """
    args: list[str] = request.args.getlist('arg', type=str)
    cmd_str: str = f'ps {"".join(args)}'
    cmd_split: list[str] = shlex.split(cmd_str)
    result: subprocess.CompletedProcess[bytes] = subprocess.run(cmd_split, capture_output=True)
    return f'<pre>{result}</pre>'


if __name__ == '__main__':
    app.run(debug=True)
