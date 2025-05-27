import random
import string
from datetime import datetime, timedelta
from typing import Any, Type
from sqlalchemy.orm import Session
from engine_data import engine, SessionLocal
from models import Author, Book, Student, ReceivingBooks


class FillingTables:
    """Заполнение таблиц данными."""
    def __init__(self):
        self.engine = engine
        self.Session = SessionLocal

    def add_authors(self):
        """Добавление авторов в таблицу."""
        session: Session = self.Session()
        try:
            session.add_all([
                Author(name='Александр', surname='Пушкин'),
                Author(name='Лев', surname='Толстой'),
                Author(name='Николай', surname='Гоголь'),
                Author(name='Михаил', surname='Лермантов'),
                Author(name='Владимир', surname='Маяковский'),
                Author(name='Фёдор', surname='Достоевский'),
                Author(name='Иван', surname='Тургенев')
            ])
            session.commit()
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def add_books(self):
        """Добавление книг в таблицу."""
        session: Session = self.Session()
        try:
            session.add_all([
                Book(name='Евгений Онегин', count=(random.randint(1, 10)), release_date=datetime(
                    1823, 1, 1).date(), author_id=1),
                Book(name='Капитанская дочка', count=(random.randint(1, 10)), release_date=datetime(
                    1836, 1, 1).date(), author_id=1),
                Book(name='Война и мир', count=(random.randint(1, 10)), release_date=datetime(
                    1865, 1, 1).date(), author_id=2),
                Book(name='Мертвые души', count=(random.randint(1, 10)), release_date=datetime(
                    1835, 1, 1).date(), author_id=3),
                Book(name='Герой нашего времени', count=(random.randint(1, 10)), release_date=datetime(
                    1840, 1, 1).date(), author_id=4),
                Book(name='Мцыри', count=(random.randint(1, 10)), release_date=datetime(
                    1840, 1, 1).date(), author_id=4),
                Book(name='Клоп', count=(random.randint(1, 10)), release_date=datetime(
                    1930, 1, 1).date(), author_id=5),
                Book(name='Баня', count=(random.randint(1, 10)), release_date=datetime(
                    1930, 1, 1).date(), author_id=5),
                Book(
                    name='Преступление и наказание', count=(random.randint(1, 10)), release_date=datetime(
                        1866, 1, 1).date(), author_id=6
                ),
                Book(name='Отцы и дети', count=(random.randint(1, 10)), release_date=datetime(
                    1862, 1, 1).date(), author_id=7),
            ])
            session.commit()
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def add_students(self):
        """Добавление студентов в таблицу."""
        names: list[str] = [
            'Александр', 'Дмитрий', 'Михаил', 'Сергей', 'Андрей', 'Алексей', 'Артём', 'Илья', 'Кирилл', 'Иван',
            'Анна', 'Елена', 'Ольга', 'Наталья', 'Ирина', 'Мария', 'Светлана', 'Татьяна', 'Екатерина', 'Юлия',
        ]
        surnames: list[str] = [
            'Иванов(а)', 'Смирнов(а)', 'Кузнецов(а)', 'Попов(а)', 'Соколов(а)', 'Лебедев(а)', 'Козлов(а)',
            'Новиков(а)', 'Морозов(а)', 'Петров(а)', 'Волков(а)', 'Соловьёв(а)', 'Васильев(а)', 'Зайцев(а)',
            'Павлов(а)', 'Семёнов(а)', 'Голубев(а)', 'Виноградов(а)', 'Богданов(а)', 'Воробьёв(а)'
        ]
        session: Session = self.Session()
        try:
            students: list[Student] = []
            for _ in range(20):
                average_score = round(random.uniform(3, 5), 2)
                students.append(
                    Student(
                        name=random.choice(names),
                        surname=random.choice(surnames),
                        phone='+79' + ''.join(random.choices('0123456789', k=9)),
                        email=''.join(
                            random.choices(string.ascii_letters + string.digits + '!#$%^&*()_-+=<>?',
                                           k=random.randint(5, 15))
                        ) + '@mail.ru',
                        average_score=average_score,
                        scholarship=average_score > 4.0,
                    )
                )
                session.add_all(students)
                session.commit()
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def add_in_table_receiving_books(self):
        """Добавление информации в таблицу о выданных книгах."""
        session: Session = self.Session()
        try:
            students: list[Type[Student]] = session.query(Student).all()
            books: Any = session.query(Book).filter(Book.count > 0).all()

            un_returned_issued_books: set = {
                r.book_id for r in session.query(ReceivingBooks.book_id).filter(ReceivingBooks.date_of_return == None)
                .all()
            }

            for student in students:
                available_books: list = [
                    book for book in books
                    if book.book_id not in un_returned_issued_books and book.count > 0
                ]
                if not available_books:
                    continue

                num_receivings: int = random.randint(1, min(3, len(available_books)))
                student_books: Any = random.sample(available_books, num_receivings)

                for book in student_books:
                    days_ago: int = random.randint(1, 30)
                    date_of_issue: datetime = datetime.now() - timedelta(days=days_ago)
                    if random.random() < 0.7:
                        days_kept: int = random.randint(1, 14)
                        date_of_return: datetime = date_of_issue + timedelta(days=days_kept)
                        book.count += 1
                    else:
                        date_of_return = None
                        book.count -= 1
                        un_returned_issued_books.add(book.book_id)

                    receiving = ReceivingBooks(
                        book_id=book.book_id,
                        student_id=student.student_id,
                        date_of_issue=date_of_issue,
                        date_of_return=date_of_return,
                    )
                    session.add(receiving)
                    session.add(book)

            session.commit()
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()
