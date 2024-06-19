dict_config: dict = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'base': {
            'format': '%(levelname)s | %(name)s | %(asctime)s | %(levelno)s | %(message)s',
        }
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'level': 'DEBUG',
            'formatter': 'base',
        },
        'http_handler': {
            'class': 'logging.handlers.HTTPHandler',
            'level': 'DEBUG',
            'formatter': 'base',
            'host': 'localhost:5000',
            'url': '/log',
            'method': 'POST',
        },
    },
    'loggers': {
        'module_logger': {
            'level': 'DEBUG',
            'handlers': ['console', 'http_handler'],
        },
    },
}
