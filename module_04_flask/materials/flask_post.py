import json
from typing import Any
from urllib.parse import unquote_plus

from flask import Flask, request

app: Flask = Flask(__name__)


@app.route('/sum', methods=['POST'])
def _sum():
    """В Postman передаем значения в form-data"""
    array1: list[int] = request.form.getlist('array1', type=int)
    array2: list[int] = request.form.getlist('array2', type=int)

    result: str = ','.join(str(a1 + a2) for (a1, a2) in zip(array1, array2))

    return f'Array of sums is [{result}]'


@app.route('/sum2', methods=['POST'])
def _sum2():
    """В Postman передаем значения в x-www-form-data"""
    form_data: str = request.get_data(as_text=True)
    print(f'form_data = {form_data}')

    request_data: str = unquote_plus(form_data)  # декодирование формата form_data = array1=1%2C2%2C3&array1=1%2C1%2C1
    print(f'request_data = {request_data}')

    arrays: dict = {}

    for encoded_chunk in request_data.split('&'):
        k, v = encoded_chunk.split('=')

        arrays[k] = [int(it) for it in v.split(',')]

    result_str = ','.join(
        str(a1 + a2) for a1, a2 in zip(arrays['array1'], arrays['array2'])
    )

    return f"Your result is [{result_str}]"


@app.route('/sum3', methods=['POST'])
def _sum3_json():
    """В Postman передаем значения в raw в формате json"""
    form_data: str = request.get_data(as_text=True)

    data_object: Any = json.loads(form_data)  # преобразовывает из формата json, как в 32-35 строке

    result_str = ','.join(
        str(a1 + a2) for a1, a2 in zip(data_object['array1'], data_object['array2'])
    )

    return f'Your result is [{result_str}]'


if __name__ == '__main__':
    app.run(debug=True)
