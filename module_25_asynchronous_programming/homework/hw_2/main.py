import time
import async_cats
import thread_cats
import process_cats
from typing import Callable

counts: list[int] = [10, 50, 100]
results: list[dict[str, int | float]] = []


def measure(method_name: str, func: Callable[[int], None], num_cats: int) -> float:
    """
    Измерение времени загрузки изображений.
    :param method_name: str - название метода.
    :param func: Callable[[int], None] - функция для выполнения.
    :param num_cats: int - количество изображений для загрузки.
    :return: float - время загрузки изображений.
    """
    start: float = time.perf_counter()
    func(num_cats)
    duration: float = time.perf_counter() - start
    print(f'[{method_name}] {num_cats} изображений котов загружено за {duration:.2f} секунд.')
    return duration


for num_cats in counts:
    print(f'\n Тестирование c {num_cats} изображениями котов.')
    row: dict[str, int | float] = {'count': num_cats}
    row['async'] = measure('Asyncio', async_cats.main, num_cats)
    row['thread'] = measure('Threading', thread_cats.main, num_cats)
    row['proc'] = measure('Multiprocessing', process_cats.main, num_cats)
    results.append(row)

# Markdown-таблица
print('\n\n### Сравнение производительности подходов\n')
print('| Кол-во котиков | Asyncio (сек)  | Threading (сек)  | Multiprocessing (сек)|')
print('|----------------|----------------|------------------|----------------------|')

for r in results:
    print(
        f'| {r["count"]:14} | {r["async"]:.2f}           '
        f'| {r["thread"]:.2f}            | {r["proc"]:.2f}                 |'
    )
