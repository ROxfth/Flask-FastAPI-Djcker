import logging.config
from dict_config_file import dict_config

logging.config.dictConfig(dict_config)
logger = logging.getLogger('appLogger')

logger.warning('warn message')
