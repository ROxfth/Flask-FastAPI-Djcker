"""
С помощью команды ps можно посмотреть список запущенных процессов.
С флагами aux эта команда выведет информацию обо всех процессах, запущенных в системе.

Запустите эту команду и сохраните выданный результат в файл:

$ ps aux > output_file.txt

Столбец RSS показывает информацию о потребляемой памяти в байтах.

Напишите функцию get_summary_rss, которая на вход принимает путь до файла с результатом выполнения команды ps aux,
а возвращает суммарный объём потребляемой памяти в человекочитаемом формате.
Это означает, что ответ надо перевести в байты, килобайты, мегабайты и так далее.
"""

import os
from typing import Any

BASE_DIR: Any = os.path.dirname(os.path.abspath(__file__))
PATH_TO_OUTPUT_FILE: str = os.path.join(BASE_DIR, 'output_file.txt')


def get_summary_rss(ps_output_file_path: str) -> str:
    """
    Функция, которая на вход принимает путь до файла с результатом выполнения команды ps aux,
    а возвращает суммарный объём потребляемой памяти.

    :param ps_output_file_path: Путь к файлу
    :return: Суммарный объём потребляемой памяти.
    """

    sum_size: int = 0
    with open(ps_output_file_path, 'r') as ps_output_file:
        while True:
            lines: str = ps_output_file.readline()
            line: list[str] = [a.strip() for a in lines.split(' ') if a.strip()]

            if line:
                if line[5].isdigit():
                    sum_size += int(line[5])
            if not lines:
                if sum_size <= 1024:
                    return f'{sum_size} B'
                elif 1024 < sum_size <= 1024**2:
                    return f'{sum_size / 1024:.2f} kB'
                elif 1024**2 < sum_size <= 1024**3:
                    return f'{sum_size / 1024**2:.2f} MB'
                else:
                    return f'{sum_size / 1024**3:.2f} GB'


if __name__ == '__main__':
    path: str = PATH_TO_OUTPUT_FILE
    summary_rss: str = get_summary_rss(path)
    print(summary_rss)
