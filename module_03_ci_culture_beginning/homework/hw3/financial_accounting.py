import datetime
from collections import defaultdict
from flask import Flask
from typing import Any

app: Flask = Flask(__name__)

storage: defaultdict = defaultdict(dict)


@app.route('/add/<string:date>/<int:number>')
def add(date: str, number: int) -> str:
    """
    Endpoint сохраняющий информацию о совершённой в рублях трате за какой-то день.

    :param date: Дата, в которой были совершены траты
    :param number: Сумма затрат
    :return: Сумму трат в данный день
    """

    date_ymd: datetime = datetime.datetime.strptime(date, '%Y%m%d')
    storage.setdefault(date_ymd.year, {}).setdefault(date_ymd.month, 0)
    storage[date_ymd.year][date_ymd.month] += number
    return f'Ваши траты за {date_ymd} = {number}'


@app.route('/calculate/<int:year>')
def calculate_year(year: int) -> str:
    """
    Endpoint получения суммарных трат за указанный год.

    :param year: Суммарные траты за указанный год
    :return: Сумму затрат за указанный год
    """

    result: Any = storage.get(year)
    if result is None:
        return f'В {year} году не было трат.'
    return f'Траты в {year} году = {sum(result.values())}'


@app.route('/calculate/<int:year>/<int:month>')
def calculate_month(year: int, month: int) -> str:
    """
    Endpoint получение суммарных трат за указанные год и месяц.

    :param year: Год
    :param month: Суммарные траты за указанный месяц
    :return: Сумму затрат за указанный месяц
    """

    result: Any = storage.get(year, {}).get(month)
    if result is None:
        return f'{year}, {month} не было трат.'
    return f'Траты за {year}, {month} = {result}'


if __name__ == '__main__':
    app.run(debug=True)
