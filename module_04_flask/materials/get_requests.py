from datetime import datetime
from typing import List, Optional
from flask import Flask, request

app: Flask = Flask(__name__)


@app.route(
    '/search/', methods=['GET'],
)  # URL - "/search/", метод - methods=["GET"]
def search():
    """Поиск данных."""
    cell_tower_ids: List[int] = request.args.getlist('cell_tower_id', type=int)  # из request,
    # получаем аргументы args, getlist - список, с названием "cell_tower_id"

    if not cell_tower_ids:  # проверка, что список cell_tower_ids не пустой
        return f'You must specify at least one cell_tower_id', 400  # если список cell_tower_ids пустой
        # то возвращаем сообщение и код ошибки 400

    for id_num in cell_tower_ids:
        if id_num < 1:
            return f'ID не может быть меньше 1.', 400

    phone_prefixes: List[str] = request.args.getlist('phone_prefix')  # получаем телефонный префикс

    correct_protocol: list[str] = ['2G', '3G', '4G']
    protocols: List[str] = request.args.getlist('protocol')  # получаем протокол
    if protocols not in correct_protocol:
        return f'Такого {protocols} протокола не существует.', 400

    signal_level: Optional[float] = request.args.get(
        'signal_level', type=float, default=None
    )  # получаем уровень сигнала

    date_from = request.args.get('date_from', type=str)
    date_to = request.args.get('date_to', type=str)
    if date_from > date_to:
        return f'Дата {date_from} не может быть больше {date_to}'

    if datetime.today().strftime('%Y%m%d'):
        return f'а дата {date_to} не может быть больше {datetime.today().strftime("%Y%m%d")}', 400

    return (
        f'Search for {cell_tower_ids} cell towers. Search criteria: '
        f'phone_prefixes={phone_prefixes}, '
        f'protocols={protocols}, '
        f'signal_level={signal_level}'
    )


if __name__ == '__main__':
    app.run(debug=True)
