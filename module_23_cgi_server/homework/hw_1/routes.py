import json
import re
from typing import Any, Callable


class WSGIApplication:
    """Классическое WSGI-приложение."""
    def __init__(self):
        """Инициализация переменных класса."""
        self.routes: dict = {}
        self.pattern_routes: list = []

    def route(self, path: str) -> Any:
        """Регистрация маршрута с указанным путем."""
        def wrapper(func):
            if '<' in path and '>' in path:
                pattern: re.Pattern[str | bytes] | re.Pattern = re.compile(path.replace(
                    '<name>', r'([^/]+)')
                )
                self.pattern_routes.append((pattern, func))
            else:
                self.routes[path] = func
            return func

        return wrapper

    def __call__(self, environ: dict[str, Any], start_response: Callable) -> list[bytes]:
        """WSGI-интерфейс, вызываемый сервером."""
        raw_path: Any = environ.get('PATH_INFO', '/')

        # Декодировка пути для кириллицы
        try:
            path = raw_path.encode('latin-1').decode('utf-8')
        except (UnicodeEncodeError, UnicodeDecodeError):
            path = raw_path

        if path != '/' and path.endswith('/'):
            path = path.rstrip('/')

        if path in self.routes:
            return self.handle_request(self.routes[path], start_response)

        for pattern, func in self.pattern_routes:
            match: Any = pattern.fullmatch(path)
            if match:
                return self.handle_request(func, start_response, match.group(1))

        return self.not_found(start_response)

    def handle_request(self, func: Any, start_response: Callable, *args: str) -> list[bytes]:
        """Обработчик запроса."""
        try:
            response_text: str = func(*args)

            status: str = '200 OK'
            headers: list[tuple[str, str]] = [('Content-Type', 'application/json; charset=utf-8')]
            start_response(status, headers)
            return [response_text.encode('utf-8')]
        except Exception as e:
            return self.server_error(start_response, str(e))

    @staticmethod
    def not_found(start_response: Callable) -> list[bytes]:
        """Обработчик ошибки 404 Not Found."""
        status: str = '404 Not Found'
        headers: list[tuple[str, str]] = [('Content-Type', 'application/json; charset=utf-8')]
        start_response(status, headers)
        return [json.dumps({'error': 'Not Found'}, ensure_ascii=False, indent=4).encode('utf-8')]

    @staticmethod
    def server_error(start_response: Callable, error: Any) -> list[bytes]:
        """Обработчик ошибки 500 Internal Server Error."""
        status: str = '500 Internal Server Error'
        headers: list[tuple[str, str]] = [('Content-Type', 'application/json; charset=utf-8')]
        start_response(status, headers)
        return [json.dumps({'error': error}, ensure_ascii=False, indent=4).encode('utf-8')]


application: WSGIApplication = WSGIApplication()


@application.route('/hello')
def say_hello() -> str:
    """Эндпоинт /hello."""
    return json.dumps({'response': 'Hello, world!'}, ensure_ascii=False, indent=4)


@application.route('/hello/<name>')
def say_hello_with_name(name) -> str:
    """Эндпоинт /hello/<name>."""
    if isinstance(name, bytes):
        name: Any = name.decode('utf-8')
    return json.dumps({'response': f'Hello, {name}!'}, ensure_ascii=False, indent=4)
