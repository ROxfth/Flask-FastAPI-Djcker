import sqlite3


def get_number_of_lucky_days(c: sqlite3.Cursor, month_number: int) -> float:
    """
    Функция, которая по номеру месяца возвращает процент очень удачных дней ребят в этом месяце по отношению к общему
    числу дней в месяце.
    :param c: sqlite3.Cursor - курсор
    :param month_number: int - номер месяца
    :return: float - процент очень удачных дней
    """
    c.execute(
        """
    SELECT COUNT(DISTINCT date)
        FROM `table_green_future`
        WHERE strftime('%m', date) = ?;
    """,
        (month_number,)
    )
    all_days_in_month = cursor.fetchone()[0]
    return all_days_in_month



if __name__ == '__main__':
    with sqlite3.connect('practise.db') as conn:
        cursor = conn.cursor()
        percent_of_lucky_days = get_number_of_lucky_days(cursor, 12)
        print(f'В декабре у ребят было {percent_of_lucky_days:.02f}% удачных дня!')
