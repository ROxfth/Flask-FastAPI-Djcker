import json
import re
from typing import Any, Callable


class WSGIApplication:
    """Классическое WSGI-приложение для обработки HTTP-запросов."""
    def __init__(self):
        """Инициализация переменных класса."""
        self.routes: dict = {'/hello': self.say_hello}
        self.pattern_routes: list = [(re.compile(r'^/hello/([^/]+)$'), self.say_hello_name)]

    def __call__(self, environ: dict[str, Any], start_response: Callable) -> list[bytes]:
        """WSGI-интерфейс, вызываемый сервером."""
        raw_path: str = environ.get('PATH_INFO', '/')

        # Декодировка пути для кириллицы
        try:
            path: str = raw_path.encode('latin-1').decode('utf-8')
        except (UnicodeEncodeError, UnicodeDecodeError):
            path = raw_path

        if path != '/' and path.endswith('/'):
            path = path.rstrip('/')

        if path in self.routes:
            return self.routes[path](start_response)

        for pattern, func in self.pattern_routes:
            match: Any = pattern.fullmatch(path)
            if match:
                return func(start_response, match.group(1))

        return self.not_found(start_response)

    @staticmethod
    def say_hello(start_response: Callable) -> list[bytes]:
        """Обработчик эндпоинта '/hello'."""
        start_response('200 OK', [('Content-Type', 'application/json; charset=utf-8')])
        body: str = json.dumps({'response': 'Hello, world!'}, ensure_ascii=False, indent=4)
        return [body.encode('utf-8')]

    @staticmethod
    def say_hello_name(start_response: Callable, name: str) -> list[bytes]:
        """Обработчик эндпоинта '/hello/<name>'."""
        start_response('200 OK', [('Content-Type', 'application/json; charset=utf-8')])
        body: str = json.dumps({'response': f'Hello, {name}!'}, ensure_ascii=False, indent=4)
        return [body.encode('utf-8')]

    @staticmethod
    def not_found(start_response: Callable) -> list[bytes]:
        """Обработчик ошибки 404 Not Found."""
        status: str = '404 Not Found'
        headers: list[tuple[str, str]] = [('Content-Type', 'application/json; charset=utf-8')]
        start_response(status, headers)
        return [json.dumps({'error': 'Not Found'}, ensure_ascii=False, indent=4).encode('utf-8')]


application: WSGIApplication = WSGIApplication()
