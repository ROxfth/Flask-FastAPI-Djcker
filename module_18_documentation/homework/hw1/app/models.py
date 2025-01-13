import sqlite3
from dataclasses import dataclass
from sqlite3 import Cursor
from typing import Optional, Union, List, Dict, Any

BOOKS: list[dict[str, str | int] | dict[str, str | int] | dict[str, str | int]] = [
    {'id': 0, 'title': 'A Byte of Python', 'author': 1},
    {'id': 1, 'title': 'Moby-Dick; or, The Whale', 'author': 2},
    {'id': 3, 'title': 'War and Peace', 'author': 3},
]

AUTHORS: list[dict[str, str | int | None] | dict[str, str | int | None] | dict[str, str | int]] = [
    {'id': 1, 'first_name': 'Chitranjan', 'last_name': 'Swaroop', 'middle_name': None},
    {'id': 2, 'first_name': 'Herman', 'last_name': 'Melville', 'middle_name': None},
    {'id': 3, 'first_name': 'Лев', 'last_name': 'Толстой', 'middle_name': 'Николаевич'},
]

DATABASE_NAME: str = 'hw18_table_books.db'
BOOKS_TABLE_NAME: str = 'books'
AUTHORS_TABLE_NAME: str = 'authors'


@dataclass
class Author:
    """ Шаблон заполнения информации об авторе. """
    first_name: str
    last_name: str
    middle_name: Optional[str] = None
    autor_id: Optional[int] = None

    def __getitem__(self, item: str) -> Union[int, str]:
        """ Возвращает значение атрибута по его имени. """
        return getattr(self, item)


@dataclass
class Book:
    """ Шаблон заполнения информации о книге. """
    title: str
    author: int
    book_id: Optional[int] = None

    def __getitem__(self, item: str) -> Union[int, str]:
        """ Возвращает значение атрибута по его имени. """
        return getattr(self, item)


def init_db(initial_record_books: List[Dict], initial_record_authors: List[Dict]) -> None:
    """ Инициализация базы данных. """
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor: Cursor = conn.cursor()
        cursor.execute('PRAGMA foreign_keys = ON;')
        cursor.execute(
            f"""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='{BOOKS_TABLE_NAME}';
            """
        )
        exists: list = cursor.fetchone()
        if not exists:
            cursor.executescript(
                f"""
                CREATE TABLE `{BOOKS_TABLE_NAME}`(
                    book_id INTEGER PRIMARY KEY AUTOINCREMENT, 
                    title VARCHAR(50) NOT NULL,
                    author INTEGER NOT NULL REFERENCES authors(author_id) ON DELETE CASCADE
                );
                """
            )
            cursor.executemany(
                f"""
                INSERT INTO `{BOOKS_TABLE_NAME}`
                (title, author) VALUES (?, ?)
                """,
                [
                    (item['title'], item['author'])
                    for item in initial_record_books
                ]
            )

        cursor.execute(
            f"""
                    SELECT name FROM sqlite_master
                    WHERE type='table' AND name='{AUTHORS_TABLE_NAME}';
                    """
        )
        exists = cursor.fetchone()
        if not exists:
            cursor.executescript(
                f"""
                        CREATE TABLE `{AUTHORS_TABLE_NAME}`(
                            autor_id INTEGER PRIMARY KEY AUTOINCREMENT, 
                            first_name VARCHAR(50) NOT NULL,
                            last_name VARCHAR(50) NOT NULL,
                            middle_name VARCHAR(50)         
                        );
                        """
            )
            cursor.executemany(
                f"""
                        INSERT INTO `{AUTHORS_TABLE_NAME}`
                        (first_name, last_name, middle_name) VALUES (?, ?, ?)
                        """,
                [
                    (item['first_name'], item['last_name'], item['middle_name'])
                    for item in initial_record_authors
                ]
            )


def _get_book_obj_from_row(row: tuple) -> Book:
    return Book(book_id=row[0], title=row[1], author=row[2])


def _get_autor_obj_from_row(row: tuple) -> Author:
    return Author(autor_id=row[0], first_name=row[1], last_name=row[2], middle_name=row[3])


def get_all_books() -> list[Book]:
    """
    Получение всех книг.
    :return: list[Book] - список всех книги
    """
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor: Cursor = conn.cursor()
        cursor.execute(f'SELECT * FROM `{BOOKS_TABLE_NAME}`')
        all_books: list = cursor.fetchall()
        return [_get_book_obj_from_row(row) for row in all_books]


def get_all_authors() -> list[Author]:
    """
    Получение всех авторов.
    :return: list[Author] - список всех авторов
    """
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor: Cursor = conn.cursor()
        cursor.execute(f'SELECT * FROM `{AUTHORS_TABLE_NAME}`')
        all_authors: list = cursor.fetchall()
        return [_get_autor_obj_from_row(row) for row in all_authors]


def add_book(book: Book) -> Book:
    """
    Добавление книги.
    :param book: Book - шаблон книги
    :return: Book - информация о добавленной книге
    """
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor: Cursor = conn.cursor()
        cursor.execute(
            f"""
            INSERT INTO `{BOOKS_TABLE_NAME}` 
            (title, author) VALUES (?, ?)
            """,
            (book.title, book.author)
        )
        book.book_id = cursor.lastrowid
        return book


def add_author(author: Author) -> Author:
    """
    Добавление автора.
    :param author: Author - шаблон автора
    :return: Author - информация о добавленном авторе
    """
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor: Cursor = conn.cursor()
        cursor.execute(
            f"""
            INSERT INTO `{AUTHORS_TABLE_NAME}` 
            (first_name, last_name, middle_name) VALUES (?, ?, ?)
            """,
            (author.first_name, author.last_name, author.middle_name)
        )
        author.id = cursor.lastrowid
        return author


def get_book_by_id(book_id: int) -> Optional[Book]:
    """
    Получение книги по id.
    :param book_id: int - id искомой книги
    :return: Optional[Book] - информация о книге
    """
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor: Cursor = conn.cursor()
        cursor.execute(
            f"""
            SELECT * FROM `{BOOKS_TABLE_NAME}` WHERE book_id = ?
            """,
            (book_id,)
        )
        book: Any = cursor.fetchone()
        if book:
            return _get_book_obj_from_row(book)


def update_book_by_id(book: Book) -> None:
    """
    Изменение данных о книге по id.
    :param book: Book - шаблон книги
    """
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor: Cursor = conn.cursor()
        cursor.execute(
            f"""
            UPDATE {BOOKS_TABLE_NAME}
            SET title = ?, author = ?
            WHERE book_id = ?
            """,
            (book.title, book.author, book.book_id)
        )
        conn.commit()


def delete_book_by_id(book_id: int) -> None:
    """
    Удаление книги по id.
    :param book_id: int - id книги
    """
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor: Cursor = conn.cursor()
        cursor.execute(
            f"""
            DELETE FROM {BOOKS_TABLE_NAME}
            WHERE book_id = ?
            """,
            (book_id,)
        )
        conn.commit()


def get_book_by_title(book_title: str) -> Optional[Book]:
    """
    Получение книги по названию.
    :param book_title: str - название книги
    :return: Optional[Book] - информация о книге
    """
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor: Cursor = conn.cursor()
        cursor.execute(
            f"""
            SELECT * FROM `{BOOKS_TABLE_NAME}` WHERE title = ?
            """,
            (book_title,)
        )
        book: Any = cursor.fetchone()
        if book:
            return _get_book_obj_from_row(book)


def get_author_by_id(author_id: int) -> Optional[Author]:
    """
    Получение автора по id
    :param author_id: int - id автора
    :return: Optional[Author] - информация об авторе
    """
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor: Cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM {AUTHORS_TABLE_NAME} WHERE autor_id = ?", (author_id,))
        row: Any = cursor.fetchone()
        if row:
            return _get_autor_obj_from_row(row)
        return None


def get_books_by_author_id(author_id: int) -> List[Book]:
    """
    Список книг по id автора
    :param author_id: int - id автора
    :return: List[Book] - список книг, написанных автором
    """
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor: Cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM {BOOKS_TABLE_NAME} WHERE author = ?", (author_id,))
        rows: list = cursor.fetchall()
        return [_get_book_obj_from_row(row) for row in rows]


def delete_author_by_id(author_id: int) -> None:
    """
    Удаление автора и его книг
    :param author_id: int - id автора
    """
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor: Cursor = conn.cursor()
        cursor.execute(f"DELETE FROM {BOOKS_TABLE_NAME} WHERE author = ?", (author_id,))
        conn.commit()
        cursor.execute(f"DELETE FROM {AUTHORS_TABLE_NAME} WHERE autor_id = ?", (author_id,))
        conn.commit()
