import time
from unittest import TestCase


class PerformanceTest(TestCase):
    """
    Метод вызывается после запуска каждого теста и позволяет очистить или закрыть ресурсы. Например, удалить созданные в
    процессе тестирования файлы или закрыть подключение к базе данных.
    В связке с setUp можно замерять время работы каждого теста.
    """
    def setUp(self):
        """
        Старт времени.
        time.perf_counter() возвращает текущее время с наибольшим доступным разрешением.
        """
        self.start = time.perf_counter()

    def tearDown(self):
        """
        Стоп времени.
        time.perf_counter() возвращает текущее время с наибольшим доступным разрешением.
        """
        self.end = time.perf_counter()
        print(self.id(), self.end - self.start)

    def test_million_appends(self):
        num = 1_000_000
        lst = []
        for i in range(num):
            lst.append(i)
        self.assertListEqual(lst, list(range(num)))
