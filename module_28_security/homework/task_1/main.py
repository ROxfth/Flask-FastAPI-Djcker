from flask import Flask, jsonify, request, Response

app: Flask = Flask(__name__)


@app.route('/', methods=['GET'])
def handler() -> Response:
    """
    Обработчик для GET-запросов.
    :return: Response - возвращает JSON с приветствием.
    """
    print(request.headers)
    return jsonify({'Hello': 'User'})


@app.route('/', methods=['POST'])
def post_handler() -> Response:
    """
    Обработчик для POST-запросов.
    :return: Response - возвращает JSON с данными.
    """
    print(request.headers)
    data: dict = request.get_json() or {}
    return jsonify({'Received': data})


@app.after_request
def add_cors(response: Response) -> Response:
    """
    Добавляет CORS-заголовки ко всем HTTP-ответам.
    :param response: Response - оригинальный http-ответ.
    :return: Response - возвращает изменённый ответ с CORS-заголовками.
    """
    response.headers['Access-Control-Allow-Origin'] = 'https://www.google.com'
    response.headers['Access-Control-Allow-Methods'] = 'GET, POST'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type, X-My-Fancy-Header'
    return response


if __name__ == '__main__':
    app.run(port=8080, debug=True)
