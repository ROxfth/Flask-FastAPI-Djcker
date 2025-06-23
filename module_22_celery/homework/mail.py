import logging
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from config import SMTP_HOST, SMTP_PORT, SMTP_PASSWORD, SMTP_USER

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def send_email(receiver: str, subject: str, body: str, attachments=None) -> None:
    """
    Отправляет пользователю `receiver` письмо по заказу `order_id` с приложенным файлом `filename`.
    :param receiver: str - получатель письма
    :param subject: str - тема письма
    :param body: str - текст письма
    :param attachments: Any - список вложений
    """

    msg: MIMEMultipart = MIMEMultipart()
    msg['From'] = SMTP_USER
    msg['To'] = receiver
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    if attachments:
        for attachment in attachments:
            with open(attachment['path'], 'rb') as f:
                part = MIMEApplication(f.read(), Name=attachment['name'])
                part['Content-Disposition'] = f'attachment; filename="{attachment["name"]}"'
                msg.attach(part)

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
        if attachments:
            for attachment in attachments:
                if os.path.exists(attachment['path']):
                    try:
                        os.remove(attachment['path'])
                    except Exception as e:
                        logger.error(f'Ошибка удаления файла {attachment["path"]}: {str(e)}')
