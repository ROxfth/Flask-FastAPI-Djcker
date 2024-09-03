import math
import time
import multiprocessing
import threading


def factorial_sum(start, end):
    """Вычисляет сумму факториалов чисел в диапазоне."""
    total = 0
    for i in range(start, end + 1):
        total += math.factorial(i)
    return total


def calculate_factorial_sum_multiprocessing(num_processes, start, end):
    """Вычисляет сумму факториалов с использованием multiprocessing."""
    with multiprocessing.Pool(processes=num_processes) as pool:
        chunk_size = (end - start + 1) // num_processes
        results = pool.map(factorial_sum,
                           [range(start + i * chunk_size, start + (i + 1) * chunk_size) for i in range(num_processes)])
        return sum(results)


def calculate_factorial_sum_threading(num_threads, start, end):
    """Вычисляет сумму факториалов с использованием threading."""
    threads = []
    results = []
    chunk_size = (end - start + 1) // num_threads
    for i in range(num_threads):
        # Создаем поток, который будет вычислять сумму факториалов
        thread = threading.Thread(target=factorial_sum, args=(start + i * chunk_size, start + (i + 1) * chunk_size))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()  # Ожидаем завершения потока
        results.append(thread.result)  # Сохраняем результат в список

    return sum(results)  # Возвращаем сумму результатов


def main():
    """Тестирует различные количества процессов/потоков для вычисления суммы факториалов."""
    start = 1
    end = 100000

    # Проверка различных количеств процессов/потоков
    for num_processes in range(1, 11):
        start_time = time.time()
        factorial_sum_multiprocessing = calculate_factorial_sum_multiprocessing(num_processes, start, end)
        end_time = time.time()
        print(f"Multiprocessing: {num_processes} процессов, время: {end_time - start_time:.4f} секунд")

    for num_threads in range(1, 11):
        start_time = time.time()
        factorial_sum_threading = calculate_factorial_sum_threading(num_threads, start, end)
        end_time = time.time()
        print(f"Threading: {num_threads} потоков, время: {end_time - start_time:.4f} секунд")

    print(f"Сумма факториалов: {factorial_sum_multiprocessing}")


if __name__ == '__main__':
    main()
