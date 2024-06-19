import logging.config
from typing import Any


class RotatingFileHandler(logging.Handler):
    """Класс-обработчик уровней логирования."""
    def __init__(self, file_name: Any, mode: str = 'a'):
        """Инициализация данных класса."""
        super().__init__()
        self.file_name = file_name
        self.mode = mode

    def emit(self, record: logging.LogRecord) -> None:
        """Метод, для отправки сообщений в нужные файлы."""
        message = self.format(record)

        if record.levelname == 'INFO' or 'ERROR' or 'WARNING' or 'CRITICAL':
            self.file_name = 'utils.log'

        with open(self.file_name, mode=self.mode) as f:
            f.write(message + '\n')


dict_config: dict = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'base': {
            'format': '%(levelname)s | %(name)s | %(asctime)s | %(levelno)s | %(message)s',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'level': 'INFO',
            'formatter': 'base',
        },
        'file': {
            'class': 'logging.handlers.TimedRotatingFileHandler',
            'level': 'INFO',
            'formatter': 'base',
            'filename': 'utils.log',
            'when': 'h',
            'interval': 10,
            'backupCount': 3,
        },
    },
    'loggers': {
        'module_logger': {
            'level': 'INFO',
            'handlers': ['file', 'console'],
        },
    },
}


def get_logger(name):
    logging.config.dictConfig(dict_config)
    logger = logging.getLogger(f'module_logger.{name}')
    return logger


if __name__ == '__main__':
    get_logger('handlers')
