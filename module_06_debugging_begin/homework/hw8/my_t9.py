"""
У нас есть кнопочный телефон (например, знаменитая Nokia 3310), и мы хотим,
чтобы пользователь мог проще отправлять СМС. Реализуем своего собственного клавиатурного помощника.

Каждой цифре телефона соответствует набор букв:
* 2 — a, b, c;
* 3 — d, e, f;
* 4 — g, h, i;
* 5 — j, k, l;
* 6 — m, n, o;
* 7 — p, q, r, s;
* 8 — t, u, v;
* 9 — w, x, y, z.

Пользователь нажимает на клавиши, например 22736368, после чего на экране печатается basement.

Напишите функцию my_t9, которая принимает на вход строку, состоящую из цифр 2–9,
и возвращает список слов английского языка, которые можно получить из этой последовательности цифр.
"""
import re
from typing import List

T9_COMBINATIONS: dict[int, str] = {
    2: '[abc]',
    3: '[def]',
    4: '[ghi]',
    5: '[jkl]',
    6: '[mno]',
    7: '[pqrs]',
    8: '[tuv]',
    9: '[wxyz]',
}


def my_t9(input_numbers: str) -> List[str]:
    """
    Функция для т9 клавиатуры.
    :param input_numbers: str - цифры вводимые на клавиатуре
    :return: List[str] - список слов английского языка
    """
    with open('../english_words', 'r') as english_words:
        all_words = english_words.readlines()
    letters: map[str] = map(lambda number: T9_COMBINATIONS[int(number)], input_numbers)
    word_str: str = '^' + ''.join(letters) + '$'
    return [word for word in all_words if re.search(word_str, word, re.IGNORECASE)]


if __name__ == '__main__':
    numbers: str = '22736368'
    words: List[str] = my_t9(numbers)
    print(*words, sep='\n')

