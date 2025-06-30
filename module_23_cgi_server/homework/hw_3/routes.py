import time
from flask import Flask, jsonify

app: Flask = Flask(__name__)


@app.route('/long_task')
def long_task():
    """Эндпоинт для имитации длительной задачи."""
    time.sleep(300)
    return jsonify(message='We did it!')
