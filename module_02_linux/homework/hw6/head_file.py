"""
Реализуйте endpoint, который показывает превью файла, принимая на вход два параметра: SIZE (int) и RELATIVE_PATH —
и возвращая первые SIZE символов файла по указанному в RELATIVE_PATH пути.

Endpoint должен вернуть страницу с двумя строками.
В первой строке будет содержаться информация о файле: его абсолютный путь и размер файла в символах,
а во второй строке — первые SIZE символов из файла:

<abs_path> <result_size><br>
<result_text>

где abs_path — написанный жирным абсолютный путь до файла;
result_text — первые SIZE символов файла;
result_size — длина result_text в символах.

Перенос строки осуществляется с помощью HTML-тега <br>.

Пример:

docs/simple.txt:
hello world!

/preview/8/docs/simple.txt
/home/user/module_2/docs/simple.txt 8
hello wo

/preview/100/docs/simple.txt
/home/user/module_2/docs/simple.txt 12
hello world!
"""

import os

from flask import Flask

app: Flask = Flask(__name__)
abs_path: str = os.path.abspath('simple.txt')


@app.route("/head_file/<int:size>/<path:relative_path>")
def head_file(size: int, relative_path: str) -> str:
    """
    Endpoint, показывающий превью файла.

    :param size: Размер файла в символах
    :param relative_path: Абсолютный путь файла
    :return: абсолютный путь и размер файла в символах, первые SIZE символов из файла
    """

    with open(relative_path, 'r') as relative_file:
        result: str = relative_file.read(size)
        fin_size: int = len(result)
        return f'<b>{relative_path}</b> {fin_size}<br>{result}'


if __name__ == '__main__':
    app.run(debug=True)
