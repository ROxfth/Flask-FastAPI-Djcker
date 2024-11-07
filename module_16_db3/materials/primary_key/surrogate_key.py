import sqlite3

# "PRAGMA foreign_keys = ON;" - дает возможность использовать ON DELETE CASCADE
ENABLE_FOREIGN_KEY = "PRAGMA foreign_keys = ON;"

# таблица пользователей
# user_id - сурогатный ключ
CREATE_USER_TABLE = """
DROP TABLE IF EXISTS 'user';
CREATE TABLE 'user' (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(255) NOT NULL,
    email TEXT VARCHAR(255) NOT NULL,
    first_name VARCHAR(255) NOT NULL
) 
"""

# таблица постов
CREATE_POST_TABLE = """
DROP TABLE IF EXISTS 'post';
CREATE TABLE 'post' (
    post_id INTEGER PRIMARY KEY AUTOINCREMENT,
    author VARCHAR(255) NOT NULL,
    content TEXT NOT NULL DEFAULT ''
);
"""

# таблица лайков.
# внешний ключ, используется для объеденения 2-х таблиц.
# ON DELETE CASCADE - удаление произойдет, если будет удалена родительская запись.
# user_id INTEGER NOT NULL REFERENCES user (user_id) ON DELETE CASCADE - 1-й случай определения внешнего ключа -
# REFERENCES, user - название таблицы, (user_id) - поле на которое ссылаемся
# FOREIGN KEY(post_id) REFERENCES post(post_id) ON DELETE CASCADE - 2-й случай, FOREIGN KEY(post_id) - колонка внешнего ключа
# PRIMARY KEY (username, post_id)
CREATE_TABLE_LIKE = """
DROP TABLE IF EXISTS 'like';
CREATE TABLE 'like' (
    username INTEGER NOT NULL REFERENCES user(username) ON DELETE CASCADE,
    post_id INTEGER NOT NULL,
    FOREIGN KEY(post_id) REFERENCES post(post_id) ON DELETE CASCADE,
    PRIMARY KEY (username, post_id)
)
"""


def create_tables() -> None:
    with sqlite3.connect("surrogate.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()

        cursor.executescript(ENABLE_FOREIGN_KEY)
        cursor.executescript(CREATE_USER_TABLE)
        cursor.executescript(CREATE_POST_TABLE)
        cursor.executescript(CREATE_TABLE_LIKE)


if __name__ == '__main__':
    create_tables()
