def dict_config(handler):
    return {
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
                'formatter': 'base'
            },
            'file': {
                '()': handler,
                'level': 'DEBUG',
                'formatter': 'base',
                'file_name': 'calc_debug.log',
                'mode': 'a'
            },
        },
        'loggers': {
            'module_logger': {
                'level': 'DEBUG',
                'handlers': ['file', 'console'],
            }
        },
    }
