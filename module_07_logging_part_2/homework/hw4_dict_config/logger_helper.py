import logging.config
from typing import Any
from dict_config_file import dict_config


class LevelFileHandler(logging.Handler):
    """Класс-обработчик уровней логирования."""
    def __init__(self, file_name: Any, mode: str = 'a'):
        """Инициализация данных класса."""
        super().__init__()
        self.file_name = file_name
        self.mode = mode

    def emit(self, record: logging.LogRecord) -> None:
        """Метод, для отправки сообщений в нужные файлы."""
        message = self.format(record)

        if record.levelname == 'DEBUG':
            self.file_name = 'calc_debug.log'

        elif record.levelname == 'ERROR':
            self.file_name = 'calc_error.log'

        with open(self.file_name, mode=self.mode) as f:
            f.write(message + '\n')


def get_logger(name):
    logging.config.dictConfig(dict_config(LevelFileHandler))
    logger = logging.getLogger(f'module_logger.{name}')
    return logger


if __name__ == '__main__':
    get_logger('handlers')
