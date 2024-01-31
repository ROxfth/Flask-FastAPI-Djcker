"""
Удобно направлять результат выполнения команды напрямую в программу с помощью конвейера (pipe):

$ ls -l | python3 get_mean_size.py

Напишите функцию get_mean_size, которая на вход принимает результат выполнения команды ls -l,
а возвращает средний размер файла в каталоге.
"""

import sys


def get_mean_size(ls_output: str) -> float:
    """
    Функция, которая на вход принимает результат выполнения команды ls -l,
    а возвращает средний размер файла в каталоге.

    :param ls_output: Результат выполнения команды ls -l,
    :return: Средний размер файла в каталоге
    """

    cnt: int = 0
    res: int = 0
    for i in ls_output.split('\n')[1:]:
        if len(i.split()) >= 4:
            cnt += 1
            res += int(i.split()[4])
    return round(res / cnt, 2)


if __name__ == '__main__':
    data: str = sys.stdin.read()
    mean_size = get_mean_size(data)
    print(mean_size)
