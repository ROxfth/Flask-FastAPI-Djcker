import random
import sqlite3

COUNTRIES: list = [
    'Англия', 'Германия', 'Франция', 'Испания', 'Италия', 'Бразилия', 'Аргентина', 'Португалия',
    'Нидерланды', 'Бельгия', 'Польша', 'Россия', 'Швейцария', 'Дания', 'Швеция'
]

add_team_in_uefa_commands: str = """
INSERT INTO uefa_commands (command_name, command_country, command_level)
    VALUES (?, ?, ?);
"""

add_team_in_uefa_draw: str = """
INSERT INTO uefa_draw (command_number, group_number)
    VALUES (?, ?);
"""


def generate_test_data(c: sqlite3.Cursor, num_of_groups: int) -> None:
    """
    Функция, генерирует данные, которыми заполняются две таблицы 'uefa_commands' и 'uefa_draw'
    :param c: sqlite3.Cursor - курсор
    :param num_of_groups: int - количество групп
    """
    c.execute('DELETE FROM uefa_commands;')
    c.execute('DELETE FROM uefa_draw;')

    if not 4 <= num_of_groups <= 16:
        raise ValueError(f'Количество групп должно быть от 4 до 16, а ввели = {num_of_groups}!')

    uefa_commands: list = []

    for i in range(num_of_groups * 4):
        uefa_commands.append(
            (f'Команда {i + 1}', random.choice(COUNTRIES),
             random.choices(['сильная', 'средняя', 'слабая'], weights=[0.25, 0.5, 0.25])[0])
        )

    c.executemany(add_team_in_uefa_commands, uefa_commands)

    team_draw: list = []

    strong_teams = [team[0] for team in uefa_commands if team[2] == 'сильная']
    medium_teams = [team[0] for team in uefa_commands if team[2] == 'средняя']
    weak_teams = [team[0] for team in uefa_commands if team[2] == 'слабая']

    for num_group in range(1, num_of_groups + 1):
        if len(strong_teams) > 0:
            team_draw.append((strong_teams[0], num_group))
            strong_teams.remove(strong_teams[0])

        if len(medium_teams) > 0:
            team_draw.append((medium_teams[0], num_group))
            medium_teams.remove(medium_teams[0])

            if medium_teams:
                team_draw.append((medium_teams[0], num_group))
                medium_teams.remove(medium_teams[0])

        if len(weak_teams) > 0:
            team_draw.append((weak_teams[0], num_group))
            weak_teams.remove(weak_teams[0])

    c.executemany(add_team_in_uefa_draw, team_draw)


if __name__ == '__main__':
    number_of_groups: int = int(input('Введите количество групп (от 4 до 16): '))
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        generate_test_data(cursor, number_of_groups)
        conn.commit()
