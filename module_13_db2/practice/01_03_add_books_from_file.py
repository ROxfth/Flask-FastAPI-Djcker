import csv
import sqlite3


def add_books_from_file(c: sqlite3.Cursor, file_name: str) -> None:
    """Считывает данные о книгах из CSV-файла и добавляет их в базу данных."""
    with open(file_name) as csv_file:
        csv_reader = csv.reader(csv_file)
        next(csv_reader)

        for row in csv_reader:
            # book_name: str = row[1]
            # author: str = row[2]
            # publish_year: int = row[3]
            # isbn: str = row[0]

            isbn, book_name, author, publish_year = row

            c.execute("""
                        INSERT INTO table_books (book_name, author, publish_year, isbn)
                        VALUES (?, ?, ?, ?)
                        """, (book_name, author, publish_year, isbn))


if __name__ == "__main__":
    with sqlite3.connect("practise.db") as conn:
        cursor = conn.cursor()
        add_books_from_file(cursor, "book_list.csv")
        conn.commit()
