from typing import Union, List

Number = Union[int, float, complex]


def find_insert_position(array: List[Number], number: Number) -> int:
    """
    Функция find_insert_position, которая принимает на вход отсортированный по не убыванию массив чисел и некое число X,
     а возвращает индекс, показывающий, на какое место нужно вставить число X, чтобы массив остался отсортированным.

    :param array: List[Number] - отсортированный по не убыванию массив чисел
    :param number: Number - некое число X
    :return: int - возвращает индекс, показывающий, на какое место нужно вставить число X, чтобы массив остался
    отсортированным
    """
    start: int = 0
    end: int = len(array) - 1

    while start <= end:
        mid = (start + end) // 2
        if number == array[mid]:
            return mid
        elif number < array[mid]:
            end = mid - 1
        else:
            start = mid + 1
    return start


if __name__ == '__main__':
    A: List[Number] = [1, 2, 3, 3, 3, 5]
    x: Number = 4
    insert_position: int = find_insert_position(A, x)
    assert insert_position == 5

    A: List[Number] = [1, 2, 3, 3, 3, 5]
    x: Number = 4
    A.insert(insert_position, x)
    assert A == sorted(A)

    print(find_insert_position(A, x))
