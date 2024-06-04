"""
Каждый лог содержит в себе метку времени, а значит, правильно организовав логирование,
можно отследить, сколько времени выполняется функция.

Программа, которую вы видите, по умолчанию пишет логи в stdout. Внутри неё есть функция measure_me,
в начале и в конце которой пишется "Enter measure_me" и "Leave measure_me".
Сконфигурируйте логгер, запустите программу, соберите логи и посчитайте среднее время выполнения функции measure_me.
"""
import json
import logging
import random
import subprocess
from datetime import datetime
from typing import List

logger = logging.getLogger(__name__)


def get_data_line(sz: int) -> List[int]:
    try:
        logger.debug('Enter get_data_line')
        return [random.randint(-(2 ** 31), 2 ** 31 - 1) for _ in range(sz)]
    finally:
        logger.debug('Leave get_data_line')


def measure_me(nums: List[int]):
    """
    Функция, в начале и в конце которой пишется "Enter measure_me"  и "Leave measure_me" .
    """
    logger.info('Enter measure_me')
    results = []
    nums.sort()

    for i in range(len(nums) - 2):
        logger.debug(f'Iteration {i}')
        left = i + 1
        right = len(nums) - 1
        target = 0 - nums[i]
        if i == 0 or nums[i] != nums[i - 1]:
            while left < right:
                s = nums[left] + nums[right]
                if s == target:
                    logger.debug(f'Found {target}')
                    results.append([nums[i], nums[left], nums[right]])
                    logger.debug(
                        f'Appended {[nums[i], nums[left], nums[right]]} to result'
                    )
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    left += 1
                    right -= 1
                elif s < target:
                    logger.debug(f'Increment left (left, right) = {left, right}')
                    left += 1
                else:
                    logger.debug(f'Decrement right (left, right) = {left, right}')

                    right -= 1

    logger.info('Leave measure_me')


def program_running_time():
    """Расчет среднего времени выполнения функции measure_me"""
    log_all_times: list = []
    with open('measure_me.log') as log_file:
        for line in log_file.readlines():
            data = json.loads(line)
            if data['message'] == 'Enter measure_me':
                log_all_times.append(datetime.strptime(data['time'], '%M:%S.%f'))

            if data['message'] == 'Leave measure_me':
                log_all_times.append(datetime.strptime(data['time'], '%M:%S.%f'))

    result = log_all_times[-1] - log_all_times[0]
    print(f'Время выполнения функции measure_me = {result}')


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        filename='measure_me.log',
        filemode='w',
        format='{"time": "%(asctime)s.%(msecs)03d", "level": "%(levelname)s", "message": "%(message)s"}',
        datefmt='%M:%S',
    )
    for it in range(15):  # 15
        data_line = get_data_line(10**3)  # 10 ** 3
        measure_me(data_line)

    program_running_time()
