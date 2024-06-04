"""
1. Сконфигурируйте логгер программы из темы 4 так, чтобы он:

* писал логи в файл stderr.txt;
* не писал дату, но писал время в формате HH:MM:SS,
  где HH — часы, MM — минуты, SS — секунды с ведущими нулями.
  Например, 16:00:09;
* выводил логи уровня INFO и выше.

2. К нам пришли сотрудники отдела безопасности и сказали, что, согласно новым стандартам безопасности,
хорошим паролем считается такой пароль, который не содержит в себе слов английского языка,
так что нужно доработать программу из предыдущей задачи.

Напишите функцию is_strong_password, которая принимает на вход пароль в виде строки,
а возвращает булево значение, которое показывает, является ли пароль хорошим по новым стандартам безопасности.
"""

import getpass
import hashlib
import logging
from functools import lru_cache

logger = logging.getLogger('password_checker')


@lru_cache
def words_extractor() -> set[str]:
    """Поиск слов более 4-х символов."""
    english_words: set[str] = set()
    with open('../english_words', 'r') as words:
        while line := words.readline():
            if len(line) >= 4:
                english_words.add(line.strip().lower())
    return english_words


def is_strong_password(password: str) -> bool:
    """Определение надежности пароля."""
    start_len: int = 4
    index: int = 0
    all_words: set[str] = words_extractor()
    password_len: int = len(password)
    while start_len <= password_len:
        if password[index: start_len + index].lower() in all_words:
            logger.warning(f'Пароль {password} является не надежным!')
            return False
        elif index + start_len > password_len + 1:
            index = 0
            start_len += 1
        else:
            index += 1
    logger.info(f'Пароль {password} является надежным.')
    return True


def input_and_check_password() -> bool:
    """Проверка вводимого пароля."""
    logger.debug('Начало input_and_check_password')
    password: str = getpass.getpass()

    if not password:
        logger.warning('Вы ввели пустой пароль.')
        return False
    elif is_strong_password(password):
        logger.warning('Вы ввели слишком слабый пароль')
        return False

    try:
        hasher = hashlib.md5()

        hasher.update(password.encode('latin-1'))

        if hasher.hexdigest() == '098f6bcd4621d373cade4e832627b4f6':
            return True
    except ValueError as ex:
        logger.exception('Вы ввели некорректный символ ', exc_info=ex)

    return False


if __name__ == '__main__':
    logging.basicConfig(
        level=logging.DEBUG,
        filename='stderr.txt',
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S',
    )
    logger.info('Вы пытаетесь аутентифицироваться в Skillbox')
    count_number: int = 3

    while count_number > 0:
        logger.info(f'У вас есть {count_number} попыток')
        if input_and_check_password():
            exit(0)
        count_number -= 1

    logger.error('Пользователь трижды ввёл не правильный пароль!')
    exit(1)
