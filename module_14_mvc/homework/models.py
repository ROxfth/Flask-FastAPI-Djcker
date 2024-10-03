import sqlite3
from contextlib import suppress
from typing import Any, Optional, List

DATA: List[dict] = [
    {'id': 0, 'title': 'A Byte of Python', 'author': 'Swaroop C. H.'},
    {'id': 1, 'title': 'Moby-Dick; or, The Whale', 'author': 'Herman Melville'},
    {'id': 3, 'title': 'War and Peace', 'author': 'Leo Tolstoy'},
]


class Book:

    def __init__(self, id: int, title: str, author: str) -> None:
        self.id: int = id
        self.title: str = title
        self.author: str = author
        self.views: int = 0

    def __getitem__(self, item: str) -> Any:
        return getattr(self, item)


def init_db(initial_records: List[dict]) -> None:
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute("""
            SELECT name FROM sqlite_master
                WHERE type='table' AND name='table_books'; 
            """
        )
        exists: Optional[tuple[str,]] = cursor.fetchone()
        # now in `exist` we have tuple with table name if table really exists in DB
        if not exists:
            cursor.executescript("""
                CREATE TABLE table_books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, 
                    title TEXT NOT NULL, 
                    author TEXT NOT NULL,
                    views INTEGER DEFAULT 0
                );
                """
            )
            cursor.executemany("""
                INSERT INTO table_books (title, author) 
                    VALUES (?, ?);
                """,
                [
                    (item['title'], item['author'])
                    for item in initial_records
                ]
            )
        with suppress(sqlite3.OperationalError):
            cursor.executescript("""
                ALTER TABLE table_books 
                ADD views INTEGER DEFAULT 0
                ;
                """
            )


def get_all_books() -> List:
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM table_books;
            """
        )
        books = cursor.fetchall()
        return [
            {'id': book[0], 'title': book[1], 'author': book[2], 'views': book[3]}
            for book in books
        ]


def add_book_to_db(title: str, author: str) -> None:
    """
    Добавление книги в базу данных.
    :param title: str - название книги
    :param author: str - автор книги
    """
    with sqlite3.connect('table_books.db') as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO table_books ('title', 'author') 
                VALUES (?, ?)
        """, (title, author))


def search_book_by_author_name(name: str) -> list[Book]:
    """
    Поиск книг автора.
    :param name: str - автор
    :return: list[Book] - возвращает все книги автора
    """
    with sqlite3.connect('table_books.db') as conn:
        cursor = conn.cursor()
        res = cursor.execute(f"""
            SELECT * FROM table_books
                WHERE author LIKE '%{name}%'
                """)
        return [Book(*row) for row in res.fetchall()]


def search_book_by_id(id: int) -> dict:
    """
    Поиск книги по ID
    :param id: int - id книги
    :return: dict - искомая книга
    """
    with sqlite3.connect('table_books.db') as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT * FROM table_books 
                WHERE id = ?;
            """,
            (id,)
        )
        book: Any = cursor.fetchone()
        if book:
            return {'id': book[0], 'title': book[1], 'author': book[2], 'views': book[3]}


def views_counter(id: int) -> None:
    """
    Счетчик просмотра книг
    :param id: int - id книги
    """
    with sqlite3.connect('table_books.db') as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE table_books 
                SET views = views + 1 
                WHERE id IN (?);
            """,
            (id,)
        )
        conn.commit()
