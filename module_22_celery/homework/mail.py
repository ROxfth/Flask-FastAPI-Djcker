import os
import smtplib
import logging
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from config import SMTP_HOST, SMTP_PORT, SMTP_PASSWORD, SMTP_USER

logging.basicConfig(level=logging.INFO)
logger: logging.Logger = logging.getLogger(__name__)


def send_email(receiver: str, subject: str, body: str, image_paths=None) -> None:
    """
    Отправляет пользователю `receiver` письмо по заказу `order_id` с приложенным файлом `filename`.
    :param receiver: str - получатель письма
    :param subject: str - тема письма
    :param body: str - текст письма
    :param image_paths: list - список путей к изображениям
    """

    msg: MIMEMultipart = MIMEMultipart('related')
    msg['From'] = SMTP_USER
    msg['To'] = receiver
    msg['Subject'] = subject

    # HTML-тело письма
    html = f"""\
        <html>
          <head></head>
          <body>
            <p>{body}<br>"""

    if image_paths:
        for i, image_path in enumerate(image_paths):
            image_cid = f"image{i}"
            html += f"""\
                <img src=""><br>"""

    html += """\
            </p>
          </body>
        </html>
        """

    msg_text: MIMEText = MIMEText(html, 'html')
    msg.attach(msg_text)

    # Добавляем изображения как встроенные
    if image_paths:
        for i, image_path in enumerate(image_paths):
            try:
                with open(image_path, 'rb') as img_file:
                    msg_image = MIMEImage(img_file.read())
                    image_cid = f'image{i}'
                    msg_image.add_header('Content-ID', f'<{image_cid}>')
                    msg.attach(msg_image)
                logger.info(f'Изображение {image_path} успешно добавлено в письмо.')
            except Exception as e:
                logger.error(f'Ошибка при добавлении изображения {image_path}: {e}')

    # Отправляем письмо
    try:
        with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, timeout=30) as server:
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.send_message(msg)
            logger.info(f'Email успешно отправлен на {receiver}')

    except smtplib.SMTPException as e:
        logger.error(f'SMTP ошибка: {str(e)}')
        raise

    except Exception as e:
        logger.error(f'Общая ошибка: {str(e)}')
        raise

    finally:
        # Очистка временных файлов
        if image_paths:
            for image_path in image_paths:
                if os.path.exists(image_path):
                    try:
                        os.remove(image_path)
                        logger.info(f'Временный файл {image_path} удален.')
                    except Exception as e:
                        logger.error(f'Ошибка удаления файла {image_path}: {e}')
