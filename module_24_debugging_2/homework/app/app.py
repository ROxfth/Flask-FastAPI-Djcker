import time
from typing import Any
from flask import Flask, jsonify, request
from prometheus_flask_exporter import PrometheusMetrics

app: Flask = Flask(__name__)
metrics: PrometheusMetrics = PrometheusMetrics(app)

metrics_counter: Any = metrics.counter(
    'custom_requests_by_status',
    'Количество запросов по статусу ответа и эндпоинту',
    labels={
        'status': lambda r: r.status_code,
        'endpoint': lambda: request.path
    }
)


@app.route('/hello')
@metrics_counter
def hello():
    """Эндпоинт, возвращающий приветственное сообщение."""
    return jsonify({'message': 'Hello my friend!'}), 200


@app.route('/long_task')
@metrics_counter
def long_task():
    """Эндпоинт, имитирующий длительную задачу."""
    time.sleep(5)
    return jsonify({'message': 'We did it!'}), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
