import logging.config


class FilterASCII(logging.Handler):
    """Класс-фильтр."""
    def filter(self, record: logging.LogRecord) -> bool:
        """Метод отсеивающий сообщения, содержащие не ASCII-символы в тексте."""
        if record.msg.isascii():
            return True
        return False


dict_config: dict = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'base': {
            'format': '%(levelname)s | %(name)s | %(asctime)s | %(levelno)s | %(message)s',
        },
    },
    'filters': {
        'ascii_filter': {
            '()': FilterASCII
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'level': 'DEBUG',
            'formatter': 'base',
            'filters': ['ascii_filter'],
        },
    },
    'loggers': {
        'module_logger': {
            'level': 'DEBUG',
            'handlers': ['console'],
        },
    },
}


def get_logger(name):
    logging.config.dictConfig(dict_config)
    logger = logging.getLogger(f'module_logger.{name}')
    return logger


if __name__ == '__main__':
    get_logger('loggers')
