import sqlite3

get_salary_employee: str = """
SELECT salary 
    FROM table_effective_manager 
    WHERE name = ?;
"""

dismissal_employee: str = """
DELETE 
    FROM table_effective_manager 
    WHERE name = ?;
"""

increase_salary_employee: str = """
UPDATE table_effective_manager
    SET salary = ?
    WHERE name = ?;
"""


def ivan_sovin_the_most_effective(c: sqlite3.Cursor, name_employee: str) -> None:
    """
    Функция, которая по имени сотрудника либо повышает его з/п, либо увольняет его.
    :param c: sqlite3.Cursor - курсор
    :param name_employee:
    """
    current_salary_employee: int = c.execute(get_salary_employee, (name_employee,)).fetchone()[0]
    print(f'Текущая зарплата сотрудника {name_employee} - {current_salary_employee}')
    salary_increase: float = current_salary_employee + current_salary_employee * 0.1

    if salary_increase < salary_ivan_sovin:
        c.execute(increase_salary_employee, (salary_increase, name_employee))
        print(f'Сотруднику - {name_employee} была увеличена зарплата до - {salary_increase}')
    else:
        c.execute(dismissal_employee, (name_employee,))
        print(f'Сотрудник - {name_employee} был уволен.')


if __name__ == '__main__':
    name: str = input('Введите имя сотрудника: ')
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        salary_ivan_sovin: int = cursor.execute("""
            SELECT salary 
                FROM table_effective_manager 
                WHERE name = 'Иван Совин'
                """).fetchone()[0]
        ivan_sovin_the_most_effective(cursor, name)
        conn.commit()
