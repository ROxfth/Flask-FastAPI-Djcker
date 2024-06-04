"""
Ваш коллега, применив JsonAdapter из предыдущей задачи, сохранил логи работы его сайта за сутки
в файле skillbox_json_messages.log. Помогите ему собрать следующие данные:

1. Сколько было сообщений каждого уровня за сутки.
2. В какой час было больше всего логов.
3. Сколько логов уровня CRITICAL было в период с 05:00:00 по 05:20:00.
4. Сколько сообщений содержит слово dog.
5. Какое слово чаще всего встречалось в сообщениях уровня WARNING.
"""
import json
import subprocess
from collections import defaultdict
from datetime import datetime
from typing import Dict, Any


def task1() -> Dict[str, int]:
    """
    1. Сколько было сообщений каждого уровня за сутки.
    @return: - словарь вида {уровень: количество}
    """
    result: dict[str, int] = {"DEBUG": 0, "INFO": 0, "WARNING": 0, "ERROR": 0, "CRITICAL": 0}
    for key, val in result.items():
        result[key] = int(
            subprocess.run(f"""grep -c '"level": "{key}"' skillbox_json_messages.log""", shell=True,
                           stdout=subprocess.PIPE).stdout.decode()
        )
    return result


def task2() -> int:
    """
    2. В какой час было больше всего логов.
    @return: - час
    """
    hours: dict = {h: 0 for h in range(24)}
    with open('skillbox_json_messages.log') as log_file:
        for line in log_file.readlines():
            data = json.loads(line)
            curr_hour = datetime.strptime(data['time'], '%H:%M:%S').hour
            hours[curr_hour] += 1
    return max(hours, key=hours.get)


def task3() -> int:
    """
    3. Сколько логов уровня CRITICAL было в период с 05:00:00 по 05:20:00.
    @return: - количество логов
    """
    command: str = """grep -E '"level": "CRITICAL"' skillbox_json_messages.log |
    grep -E '"time": "(17:([0-1][0-9]):[0-5][0-9])"' | wc -l"""
    result: str = subprocess.run(command, shell=True, stdout=subprocess.PIPE).stdout.decode()
    return int(result)


def task4() -> int:
    """
    4. Сколько сообщений содержат слово dog.
    @return: - количество сообщений
    """
    command: str = """grep -c "dog" skillbox_json_messages.log"""
    result: str = subprocess.run(command, shell=True, stdout=subprocess.PIPE).stdout.decode()
    return int(result)


def task5() -> str:
    """
    5. Какое слово чаще всего встречалось в сообщениях уровня WARNING.
    @return: - слово
    """
    warning_words: list = []
    for level in log_all_lines:
        if level["level"] == "WARNING":
            warning_words.append(level["message"])
    word_count: defaultdict[Any, int] = defaultdict(int)
    for message in warning_words:
        for word in message.split():
            word_count[word] += 1
    return max(word_count, key=word_count.get)


if __name__ == '__main__':
    log_all_lines: list = []
    with open('skillbox_json_messages.log') as log_file:
        for line in log_file.readlines():
            log_all_lines.append(json.loads(line.rstrip()))

    tasks = (task1, task2, task3, task4, task5)
    for i, task_fun in enumerate(tasks, 1):
        task_answer = task_fun()
        print(f'{i}. {task_answer}')
