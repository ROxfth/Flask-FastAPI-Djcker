"""
Заменим сообщение "The requested URL was not found on the server" на что-то более информативное.
Например, выведем список всех доступных страниц с возможностью перехода по ним.

Создайте Flask Error Handler, который при отсутствии запрашиваемой страницы будет выводить
список всех доступных страниц на сайте с возможностью перехода на них.
"""
from flask import Flask, request

app = Flask(__name__)


def has_no_empty_params(rule) -> bool:
    defaults = rule.defaults if rule.defaults is not None else ()
    arguments = rule.arguments if rule.arguments is not None else ()
    return len(defaults) >= len(arguments)


@app.errorhandler(404)
def not_found(e):
    """
    Функция, для несуществующей страницы.
    :param e: - ошибка
    :return: str - ссылки на доступные страницы
    """
    links: list = []
    for rule in app.url_map.iter_rules():
        if "GET" in rule.methods and has_no_empty_params(rule):
            url = rule.rule
            links.append(f'<p><a href="{url}">{url}</a></p>')
    urls: str = '\n'.join(links)
    return (
        f'<p>Страница не найдена</p>'
        f'<p>Ошибка {e}</p>'
        f'<p>Вы можете посетить другие страницы:</p>{urls}'
    )


@app.route('/dogs', endpoint="qwe")
def dogs():
    """Endpoint на страницу с пёсиками."""
    return 'Страница с пёсиками'


@app.route('/cats')
def cats():
    """Endpoint на страницу с котиками."""
    return 'Страница с котиками'


@app.route('/cats/1')
def cat_page(cat_id: int):
    """Endpoint на страницу с определенным котиком."""
    return f'Страница с котиком {cat_id}'


@app.route('/index')
def index():
    """Endpoint на главную страницу."""
    return 'Главная страница'


if __name__ == '__main__':
    app.run(debug=True)
