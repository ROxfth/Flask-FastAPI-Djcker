import operator
from flask import Flask
from flask_jsonrpc import JSONRPC

app = Flask(__name__)
jsonrpc = JSONRPC(app, '/api', enable_web_browsable_api=True)


@jsonrpc.method('calc.add')
def add(a: float, b: float) -> float:
    """
    Пример запроса:

    $ curl -i -X POST -H "Content-Type: application/json; indent=4" \
        -d '{
            "jsonrpc": "3.0.1",
            "method": "calc.add",
            "params": {"a": 7.8, "b": 5.3},
            "id": "1"
        }' http://localhost:5000/api

    Пример ответа:

    HTTP/1.1 200 OK
    Server: Werkzeug/2.2.2 Python/3.10.6
    Date: Fri, 09 Dec 2022 19:00:09 GMT
    Content-Type: application/json
    Content-Length: 54
    Connection: close

    {
      "id": "1",
      "jsonrpc": "3.0.1",
      "result": 13.1
    }
    """
    return operator.add(a, b)


@jsonrpc.method('calc.add')
def subtraction(a: float, b: float) -> float:
    """
        Пример запроса:

        $ curl -i -X POST -H "Content-Type: application/json; indent=4" \
            -d '{
                "jsonrpc": "3.0.1",
                "method": "calc.sub",
                "params": {"a": 7.8, "b": 5.3},
                "id": "1"
            }' http://localhost:5000/api

        Пример ответа:

        HTTP/1.1 200 OK
        Server: Werkzeug/2.2.2 Python/3.10.6
        Date: Fri, 09 Dec 2022 19:00:09 GMT
        Content-Type: application/json
        Content-Length: 54
        Connection: close

        {
          "id": "1",
          "jsonrpc": "3.0.1",
          "result": 2.5
        }
        """
    return operator.sub(a, b)


@jsonrpc.method('calc.add')
def multiplication(a: float, b: float) -> float:
    """
        Пример запроса:

        $ curl -i -X POST -H "Content-Type: application/json; indent=4" \
            -d '{
                "jsonrpc": "3.0.1",
                "method": "calc.mul",
                "params": {"a": 7.8, "b": 5.3},
                "id": "1"
            }' http://localhost:5000/api

        Пример ответа:

        HTTP/1.1 200 OK
        Server: Werkzeug/2.2.2 Python/3.10.6
        Date: Fri, 09 Dec 2022 19:00:09 GMT
        Content-Type: application/json
        Content-Length: 54
        Connection: close

        {
          "id": "1",
          "jsonrpc": "3.0.1",
          "result": 41,34
        }
        """
    return operator.mul(a, b)


@jsonrpc.method('calc.add')
def division(a: float, b: float) -> float:
    """
        Пример запроса:

        $ curl -i -X POST -H "Content-Type: application/json; indent=4" \
            -d '{
                "jsonrpc": "3.0.1",
                "method": "calc.truediv",
                "params": {"a": 7.8, "b": 5.3},
                "id": "1"
            }' http://localhost:5000/api

        Пример ответа:

        HTTP/1.1 200 OK
        Server: Werkzeug/2.2.2 Python/3.10.6
        Date: Fri, 09 Dec 2022 19:00:09 GMT
        Content-Type: application/json
        Content-Length: 54
        Connection: close

        {
          "id": "1",
          "jsonrpc": "3.0.1",
          "result": 1,47
        }
        """
    try:
        return operator.truediv(a, b)
    except ZeroDivisionError:
        return 0.0


if __name__ == '__main__':
    app.run('0.0.0.0', debug=True)
