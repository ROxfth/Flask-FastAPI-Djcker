"""
В этом файле будут секретные данные

Для создания почтового сервиса воспользуйтесь следующими инструкциями

- Yandex: https://yandex.ru/support/mail/mail-clients/others.html
- Google: https://support.google.com/mail/answer/7126229?visit_id=638290915972666565-928115075
"""

import os
from dotenv import load_dotenv

load_dotenv()

# https://yandex.ru/support/mail/mail-clients/others.html

SMTP_USER: str = os.getenv('EMAIL_USER')
# SMTP_HOST: str = 'smtp.yandex.ru'
SMTP_HOST: str = 'smtp.mail.ru'
SMTP_PASSWORD: str = os.getenv('PASSWORD')
SMTP_PORT: int = 465

# Настройки приложения
UPLOAD_FOLDER: str = 'uploads'
PROCESSED_FOLDER: str = 'processed'
ALLOWED_EXTENSIONS: set[str] = {'png', 'jpg', 'jpeg', 'gif'}
SUBSCRIBERS_FILE: str = 'subscribers.txt'
