import sqlite3

TABLE_ACTORS = """
DROP TABLE IF EXISTS 'actors';
CREATE TABLE 'actors' (
    act_id INTEGER PRIMARY KEY AUTOINCREMENT,
    act_first_name VARCHAR(50) NOT NULL,
    act_last_name VARCHAR(50) NOT NULL,
    act_gender VARCHAR(1) NOT NULL
);
"""

TABLE_MOVIE = """
DROP TABLE IF EXISTS 'movie';
CREATE TABLE 'movie' (
    mov_id INTEGER PRIMARY KEY AUTOINCREMENT,
    mov_title VARCHAR(50) NOT NULL
);
"""

TABLE_DIRECTOR = """
DROP TABLE IF EXISTS 'director';
CREATE TABLE 'director' (
    dir_id INTEGER PRIMARY KEY AUTOINCREMENT,
    dir_first_name VARCHAR(50) NOT NULL,
    dir_last_name VARCHAR(50) NOT NULL
);
"""

TABLE_MOVIE_CAST = """
DROP TABLE IF EXISTS 'movie_cast';
CREATE TABLE 'movie_cast' (
    act_id INTEGER NOT NULL REFERENCES actors(act_id) ON DELETE CASCADE,
    mov_id INTEGER NOT NULL REFERENCES movie(mov_id) ON DELETE CASCADE,
    role VARCHAR(50) NOT NULL
);
"""

TABLE_OSCAR_AWARDED = """
DROP TABLE IF EXISTS 'oscar_awarded';
CREATE TABLE 'oscar_awarded' (
    award_id INTEGER PRIMARY KEY AUTOINCREMENT,
    mov_id INTEGER NOT NULL REFERENCES movie(mov_id) ON DELETE CASCADE
);
"""

TABLE_MOVIE_DIRECTION = """
DROP TABLE IF EXISTS 'movie_direction';
CREATE TABLE 'movie_direction' (
    dir_id INTEGER NOT NULL REFERENCES director(dir_id) ON DELETE CASCADE,
    mov_id INTEGER NOT NULL REFERENCES movie(mov_id) ON DELETE CASCADE
);
"""


def create_tables():
    with sqlite3.connect('creating_scheme.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.executescript(TABLE_ACTORS)
        cursor.executescript(TABLE_MOVIE)
        cursor.executescript(TABLE_DIRECTOR)
        cursor.executescript(TABLE_MOVIE_CAST)
        cursor.executescript(TABLE_OSCAR_AWARDED)
        cursor.executescript(TABLE_MOVIE_DIRECTION)


if __name__ == '__main__':
    create_tables()
