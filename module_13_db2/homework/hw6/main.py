import sqlite3
import datetime

delete_table: str = """DELETE FROM table_friendship_schedule"""

getting_employees: str = """
SELECT id, preferable_sport 
    FROM table_friendship_employees
"""

adding_workers_by_shifts: str = """
INSERT INTO table_friendship_schedule (employee_id, date) 
VALUES (?, ?)
"""


def update_work_schedule(c: sqlite3.Cursor) -> None:
    """
    Функция, которая позволяет изменить расписание смен с учётом личных предпочтений рабочих.
    :param c: sqlite3.Cursor - курсор
    """

    c.execute(delete_table)

    unavailable_workers_by_day: dict[str, list] = {
        'Monday': [],
        'Tuesday': [],
        'Wednesday': [],
        'Thursday': [],
        'Friday': [],
        'Saturday': [],
        'Sunday': []
    }

    available_workers_by_day: dict[str, list[int]] = {
        'Monday': list(range(1, 367)),
        'Tuesday': list(range(1, 367)),
        'Wednesday': list(range(1, 367)),
        'Thursday': list(range(1, 367)),
        'Friday': list(range(1, 367)),
        'Saturday': list(range(1, 367)),
        'Sunday': list(range(1, 367))
    }

    workers = c.execute(getting_employees).fetchall()

    for id_worker, preferable_sport in workers:
        if preferable_sport == 'футбол':
            unavailable_workers_by_day['Monday'].append(id_worker)
        elif preferable_sport == 'хоккей':
            unavailable_workers_by_day['Tuesday'].append(id_worker)
        elif preferable_sport == 'шахматы':
            unavailable_workers_by_day['Wednesday'].append(id_worker)
        elif preferable_sport == 'SUP-сёрфинг':
            unavailable_workers_by_day['Thursday'].append(id_worker)
        elif preferable_sport == 'бокс':
            unavailable_workers_by_day['Friday'].append(id_worker)
        elif preferable_sport == 'Dota2':
            unavailable_workers_by_day['Saturday'].append(id_worker)
        elif preferable_sport == 'шахбокс':
            unavailable_workers_by_day['Sunday'].append(id_worker)

    for day_of_week in available_workers_by_day:
        available_workers_by_day[day_of_week] = [
            worker for worker in available_workers_by_day[day_of_week]
            if worker not in unavailable_workers_by_day[day_of_week]
        ]

    for i in range(1, 367):
        day = datetime.datetime(2024, 1, 1) + datetime.timedelta(days=i - 1)
        day_of_week = day.strftime('%A')
        for j in range(1, 11):
            if available_workers_by_day[day_of_week]:
                worker = available_workers_by_day[day_of_week].pop()
                c.execute(adding_workers_by_shifts, (worker, day))


if __name__ == '__main__':
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        update_work_schedule(cursor)
        conn.commit()
