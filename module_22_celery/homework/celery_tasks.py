"""
В этом файле будут Celery-задачи
"""
import os
import zipfile
import uuid
from typing import Optional
from celery import Celery
from image import blur_image
from mail import send_email
from config import PROCESSED_FOLDER

celery: Celery = Celery(
    'celery_tasks',
    broker='redis://localhost:6379/0',
    backend='redis://localhost:6379/1'
)

celery.conf.update(
    imports=['celery_tasks'],
    task_serializer='json',
    result_serializer='json',
    accept_content=['json'],
    beat_schedule={
        'weekly-digest': {
            'task': 'celery_tasks.weekly_digest',
            'schedule': 604800.0,
        },
    }
)


@celery.task(name='celery_tasks.process_image', bind=True)
def process_image(self, src_path: str, dst_folder: str) -> Optional[str]:
    """Обработка одного изображения."""
    try:
        filename: str = f"blurred_{uuid.uuid4()}_{os.path.basename(src_path)}"
        dst_path: str = os.path.join(dst_folder, filename)
        blur_image(src_path, dst_path)

        return dst_path

    except Exception as e:
        self.update_state(state='FAILURE', meta={
            'exc': type(e).__name__,
            'exc_message': str(e),
        })
        raise


@celery.task(name='celery_tasks.create_archive')
def create_archive(processed_paths: list, email: str) -> dict[str, str]:
    """Создание ZIP-архива из обработанных изображений."""
    zip_path: str = ''
    try:
        zip_filename: str = f'{uuid.uuid4()}.zip'
        zip_path: str = os.path.join(PROCESSED_FOLDER, zip_filename)

        with zipfile.ZipFile(zip_path, 'w') as zip_file:
            for img_path in processed_paths:
                print(f'Запись в архив: {img_path}')
                if os.path.exists(img_path):
                    filename: str = os.path.basename(img_path)
                    zip_file.write(img_path, filename)
        return {
            'path': zip_path,
            'name': 'blurred_images.zip',
            'email': email
        }

    except Exception as e:
        if 'zip_path' in locals() and os.path.exists(zip_path):
            os.remove(zip_path)
        raise


@celery.task(name='celery_tasks.send_processing_result')
def send_processing_result(archive_info: dict[str, str]) -> bool:
    """Отправка результата обработки по email."""
    try:
        send_email(
            receiver=archive_info['email'],
            subject='Ваши обработанные изображения.',
            body='Ваши изображения с примененным эффектом размытия прикреплены к этому письму.',
            attachments=[{
                'path': archive_info['path'],
                'name': archive_info['name']
            }]
        )

        if os.path.exists(archive_info['path']):
            os.remove(archive_info['path'])

        return True
    except Exception as e:
        print(f'Не удалось отправить электронное письмо: {str(e)}')
        print(f'Архив сохранен в: {archive_info["path"]}')
        raise


@celery.task(name='celery_tasks.weekly_digest')
def weekly_digest():
    """Еженедельная рассылка для подписчиков."""
    from app import get_subscribers
    subscribers: set[str] = get_subscribers()
    for email in subscribers:
        try:
            send_email(
                receiver=email,
                subject='Еженедельные новости от сервиса обработки изображений.',
                body='Спасибо, что используете наш сервис! Вот ваша еженедельная рассылка.'
            )
        except Exception as e:
            print(f'Отправка на {email}: {str(e)} не удалась.')

    return len(subscribers)
