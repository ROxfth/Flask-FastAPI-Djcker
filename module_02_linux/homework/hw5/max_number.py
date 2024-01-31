"""
Реализуйте endpoint, начинающийся с /max_number, в который можно передать список чисел, разделённых слешем /.
Endpoint должен вернуть текст «Максимальное переданное число {number}»,
где number — выделенное курсивом наибольшее из переданных чисел.

Примеры:

/max_number/10/2/9/1
Максимальное число: 10

/max_number/1/1/1/1/1/1/1/2
Максимальное число: 2

"""

from flask import Flask

app: Flask = Flask(__name__)


@app.route('/max_number/<path:numbers>')
def max_number(numbers: str) -> str:
    """
    Endpoint, /max_number/<path:numbers>, который возвращает строку с максимальным числом.

    :param numbers: Список чисел, разделённых слешем
    :return: Максимальное число
    """

    str_split: list[str] = numbers.split('/')
    result: list = list()
    for symbol in str_split:
        try:
            if symbol.isdigit():
                result.append(int(symbol))
        except ValueError:
            return 'Ошибка, должны быть целые числа.'
    return f'Максимальное переданное число: <i>{max(result)}</i>'


if __name__ == '__main__':
    app.run(debug=True)
