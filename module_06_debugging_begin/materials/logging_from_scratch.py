import getpass
import hashlib
import logging

logger = logging.getLogger('password_checker')


def input_and_check_password():
    logger.debug('Начало функции input_and_check_password')
    password: str = getpass.getpass()

    if not password:
        logger.warning('Вы ввели пустой пароль.')
        return False

    try:
        hasher = hashlib.md5()
        logger.debug(f'Мы создали объект hasher {hasher!r}')
        hasher.update(password.encode('latin-1'))

        if hasher.hexdigest() == '098f6bcd4621d373cade4e832627b4f6':
            return True

    except ValueError as ex:
        logger.exception('Вы ввели не корректный символ!', exc_info=ex)

    return False


if __name__ == '__main__':
    logging.basicConfig(level=logging.DEBUG)
    logger.info('Вы пытаетесь аутентифицироваться в ...')
    count_number: int = int(input(
        'сколько раз пользователь хочет ввести пароль?Минимальное количество раз — два, максимальное — десять: '
    ))
    logger.info(f'У вас есть {count_number} попыток.')
    count: int = 0
    while count_number > 0:
        if input_and_check_password():
            exit(0)
        count_number -= 1
        count += 1
    logger.error(f'Пользователь ввел {count} раз(а) не верный пароль!')
    exit(1)
