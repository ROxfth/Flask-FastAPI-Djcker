import logging.config
from typing import Union, Callable
from operator import sub, mul, truediv, add
from logger_helper import get_logger

OPERATORS = {
    '+': add,
    '-': sub,
    '*': mul,
    '/': truediv,
}

Numeric = Union[int, float]

logger = get_logger('utils')
logger.setLevel(logging.INFO)


def string_to_operator(value: str) -> Callable[[Numeric, Numeric], Numeric]:
    """
    Convert string to arithmetic function
    :param value: basic arithmetic function
    """
    # logger.info('Function - string_to_operator')
    if not isinstance(value, str):
        logger.error(f'wrong operator type - {value}')
        raise ValueError("wrong operator type")

    if value not in OPERATORS:
        logger.error(f'wrong operator value - {value}')
        raise ValueError("wrong operator value")

    return OPERATORS[value]
