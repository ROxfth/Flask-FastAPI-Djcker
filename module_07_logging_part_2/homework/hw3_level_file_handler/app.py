import logging
from utils import string_to_operator
from logger_helper import get_logger

logger = get_logger('app')
custom_handler = logging.StreamHandler()
logger.addHandler(custom_handler)
formatter = logging.Formatter(fmt='%(levelname)s | %(name)s | %(asctime)s | %(levelno)s | %(message)s')
custom_handler.setFormatter(formatter)
logger.setLevel(logging.DEBUG)


def calc(args: str):
    """
    Консольный калькулятор для двух чисел.
    :param args: str - входные данные для функции calc()
    """
    logger.info(f'Arguments: {args}')

    num_1 = args[0]
    operator = args[1]
    num_2 = args[2]

    try:
        num_1 = float(num_1)
    except ValueError as e:
        logger.error(f'Error while converting number 1: {e}')

    try:
        num_2 = float(num_2)
    except ValueError as e:
        logger.error(f'Error while converting number 1: {e}')

    operator_func = string_to_operator(operator)

    result = operator_func(num_1, num_2)

    logger.info(f'Result: {result}')
    logger.info(f'{num_1} {operator} {num_2} = {result}')


if __name__ == '__main__':

    # calc(sys.argv[1:])
    calc('2+3')
    # calc('2q3')
