from flask import Flask, request, Response, render_template_string

HTML: str = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
</head>
<body>
  {{ user_input }}
</body>
</html>
"""

app: Flask = Flask(__name__)


@app.route('/', methods=['GET'])
def handler() -> str:
    """
    Обрабатывает GET-запросы и отображает HTML-шаблон на основе введенных пользователем данных.
    :return: str - возвращает HTML-шаблон в виде строки.
    """
    user_input: str = request.args.get('user_input', '')
    return render_template_string(HTML, user_input=user_input)


@app.after_request
def xss_change(response: Response) -> Response:
    """
    Добавляет заголовок Content-Security-Policy для предотвращения выполнения встроенных скриптов.
    :param: Response - объект ответа
    :return: Response - измененный ответ с заголовком CSP
    """
    response.headers.add('Content-Security-Policy', 'script-src "none";')
    return response


if __name__ == '__main__':
    app.run(port=8080, debug=True)
