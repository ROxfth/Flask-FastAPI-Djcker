"""
В этом файле будет ваше Flask-приложение
"""
import os
import uuid
from typing import Any
from flask import Flask, request, jsonify, Response
from celery import chain, group
from celery.exceptions import CeleryError
from celery.result import AsyncResult, GroupResult
from config import UPLOAD_FOLDER, PROCESSED_FOLDER, ALLOWED_EXTENSIONS, SUBSCRIBERS_FILE
from werkzeug.utils import secure_filename
from celery_tasks import celery, create_archive, send_processing_result

app: Flask = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024

celery.conf.update(
    broker_url='redis://localhost:6379/0',
    result_backend='redis://localhost:6379/1',
    task_serializer='json',
    result_serializer='json',
    accept_content=['json'],
    enable_utc=True,
    timezone='Europe/Moscow'
)

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PROCESSED_FOLDER, exist_ok=True)


def allowed_file(filename: Any) -> bool:
    """
    Проверяет допустимость расширения файла.
    :param filename: Any - на вход получаем имя файла
    :return: bool - возвращает допустимость расширения файла
    """
    return '.' in filename and \
        filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def save_subscribers(subscribers: Any) -> None:
    """
    Сохраняет список подписчиков в файл.
    :param subscribers: Any - файл с подписчиками
    """
    with open(SUBSCRIBERS_FILE, 'w') as f:
        for email in subscribers:
            f.write(email + '\n')


def get_subscribers() -> set[str]:
    """
    Возвращает список подписчиков из файла.
    :return: set[str] - список подписчиков из файла
    """
    subscribers: set[str] = set()
    if os.path.exists(SUBSCRIBERS_FILE):
        with open(SUBSCRIBERS_FILE, 'r') as f:
            for line in f:
                email: str = line.strip()
                if email:
                    subscribers.add(email)
    return subscribers


@app.route('/blur', methods=['POST'])
def blur_images() -> tuple[Response, int]:
    """Запускает обработку изображений."""
    if 'email' not in request.form:
        return jsonify({'error': 'Требуется адрес электронной почты.'}), 400

    email: str = request.form['email']

    # Проверяем загруженные файлы
    if 'images' not in request.files:
        return jsonify({'error': 'Изображения не загружены.'}), 400

    files: list = request.files.getlist('images')
    if len(files) == 0:
        return jsonify({'error': 'Изображения не выбраны'}), 400

    # Сохраняем файлы и создаем задачи
    image_paths: list[str] = []

    for file in files:
        if file.filename == '':
            continue

        if file and allowed_file(file.filename):
            filename: str = secure_filename(f"{uuid.uuid4()}_{file.filename}")
            file_path: str = os.path.join(UPLOAD_FOLDER, filename)
            file.save(file_path)
            image_paths.append(file_path)

    if not image_paths:
        return jsonify({'error': 'Нет допустимых изображений для обработки.'}), 400

    # Создаем группу задач для обработки
    processing_tasks: list = []
    for path in image_paths:
        task = celery.signature('celery_tasks.process_image', args=(path, PROCESSED_FOLDER))
        processing_tasks.append(task)

    processing_group: group = group(processing_tasks)

    # цепочка задач
    try:
        result: GroupResult = processing_group.apply_async()
        results = result.get()
        result_chain: Any | None = chain(
            create_archive.s(processed_paths=results, email=email),
            send_processing_result.s()
        ).apply_async()

        if result_chain is None or result_chain.id is None:
            raise ValueError('Celery не вернул task_id')

        return jsonify({
            'task_id': result_chain.id,
            'message': f'Обработка {len(processing_tasks)} изображений начата.'
        }), 202
    except CeleryError as e:
        print(f'Ошибка при постановке задачи в очередь: {e}')
        return jsonify({'error': f'Ошибка при постановке задачи в очередь: {e}'}), 500
    except ValueError as e:
        print(f'Ошибка в celery: {e}')
        return jsonify({'error': f'Ошибка в celery: {e}'}), 500


@app.route('/status/<task_id>', methods=['GET'])
def get_task_status(task_id: Any) -> tuple[Response, int]:
    """Возвращает статус задачи"""
    try:
        task: AsyncResult = AsyncResult(task_id, app=celery)

        if not task.backend or not hasattr(task.backend, '_get_task_meta_for'):
            return jsonify({'error': 'Бэкенд результатов не настроен или недоступен'}), 500

        response: dict[str, str | None] = {
            'task_id': task_id,
            'status': task.state,
            'result': task.result if task.ready() else None
        }

        if task.failed():
            response['error'] = str(task.result)
            response['traceback'] = task.traceback

        return jsonify(response), 200

    except Exception as e:
        print(f'Ошибка при получении статуса задачи: {e}')
        return jsonify({'error': str(e)}), 500


@app.route('/subscribe', methods=['POST'])
def subscribe() -> tuple[Response, int]:
    """Добавляет email в список подписчиков."""
    if 'email' not in request.json:
        return jsonify({'error': 'Требуется адрес электронной почты.'}), 400

    email: Any = request.json['email']
    subscribers: set[str] = get_subscribers()

    if email in subscribers:
        return jsonify({'message': 'Подписчик уже подписан на почту.'}), 200

    subscribers.add(email)
    save_subscribers(subscribers)

    return jsonify({
        'email': email,
        'message': 'Недельная подписка оформлена.'
    }), 200


@app.route('/unsubscribe', methods=['POST'])
def unsubscribe() -> tuple[Response, int]:
    """Удаляет email из списка подписчиков"""
    if 'email' not in request.json:
        return jsonify({'error': 'Требуется адрес электронной почты.'}), 400

    email: Any = request.json['email']
    subscribers: set[str] = get_subscribers()

    if email not in subscribers:
        return jsonify({'message': 'Адрес электронной почты не найден в подписчиках.'}), 200

    subscribers.remove(email)
    save_subscribers(subscribers)

    return jsonify({
        'email': email,
        'message': 'Отписка выполнена.'
    }), 200


if __name__ == '__main__':
    app.run(debug=True)
