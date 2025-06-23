import random
import time

from datetime import datetime
from flask import Flask, request, jsonify
from celery import Celery, group
from celery.result import GroupResult

app = Flask(__name__)

# Конфигурация Celery
celery = Celery(
    app.name,
    broker='redis://localhost:6379/0',
    backend='redis://localhost:6379/0',
    task_serializer='json',
    result_serializer='json',
    accept_content=['json'],
    result_expires=3600  # Хранить результаты 1 час
)

# Кэш для хранения информации о контроле
control_cache = {
    'last_updated': None,
    'data': None,
    'cache_ttl': 10  # seconds
}


# Задача Celery для обработки изображения
@celery.task(bind=True)
def process_image(self, image_id):
    """Обрабатывает изображение с заданным ID."""
    delay = random.randint(5, 15)
    time.sleep(delay)
    return {
        'image_id': image_id,
        'status': 'processed',
        'processing_time': delay,
        'timestamp': datetime.now().isoformat()
    }


@app.route('/process_images', methods=['POST'])
def process_images():
    """Запускает обработку списка изображений."""
    images = request.json.get('images')

    if not images or not isinstance(images, list):
        return jsonify({'error': 'Missing or invalid images parameter'}), 400

    try:
        task_group = group(
            process_image.s(image_id)
            for image_id in images
        )
        result = task_group.apply_async()
        result.save()  # Сохраняем группу в бэкенде

        return jsonify({
            'group_id': result.id,
            'task_ids': [task.id for task in result.children],
            'message': f'Processing {len(images)} images started',
            'timestamp': datetime.now().isoformat()
        }), 202
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/status/<group_id>', methods=['GET'])
def get_group_status(group_id):
    """Возвращает статус выполнения группы задач."""
    try:
        result = GroupResult.restore(group_id, app=celery)

        if not result:
            return jsonify({'error': 'Group not found or expired'}), 404

        completed = result.completed_count()
        total = len(result)

        response = {
            'group_id': group_id,
            'status': 'completed' if result.ready() else 'processing',
            'progress': f"{completed}/{total}",
            'percentage': round(completed / total * 100, 1) if total > 0 else 0,
            'completed_tasks': completed,
            'total_tasks': total,
            'timestamp': datetime.now().isoformat()
        }

        if result.ready():
            response['results'] = [task.result for task in result.results if task.ready()]

        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/cancel/<group_id>', methods=['POST'])
def cancel_group(group_id):
    """Отменяет выполнение группы задач."""
    try:
        result = GroupResult.restore(group_id, app=celery)

        if not result:
            return jsonify({'error': 'Group not found or expired'}), 404

        # Отменяем все задачи в группе
        result.revoke(terminate=True)

        return jsonify({
            'group_id': group_id,
            'status': 'cancelled',
            'cancelled_tasks': len(result),
            'message': 'Group processing cancelled',
            'timestamp': datetime.now().isoformat()
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/control', methods=['GET'])
def get_control_info():
    """Возвращает информацию о состоянии Celery с кэшированием."""
    global control_cache

    now = datetime.now()

    # Обновляем кэш если данные устарели
    if (control_cache['last_updated'] is None or
            (now - control_cache['last_updated']).total_seconds() > control_cache['cache_ttl']):

        try:
            inspector = celery.control.inspect()

            control_data = {
                'active': inspector.active() or {},
                'scheduled': inspector.scheduled() or {},
                'reserved': inspector.reserved() or {},
                'stats': inspector.stats() or {},
                'registered_tasks': inspector.registered() or {},
                'timestamp': now.isoformat()
            }

            control_cache['data'] = control_data
            control_cache['last_updated'] = now
        except Exception as e:
            return jsonify({'error': f'Control inspection failed: {str(e)}'}), 500

    return jsonify(control_cache['data']), 200


if __name__ == '__main__':
    app.run(debug=True)
