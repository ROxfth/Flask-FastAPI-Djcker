from datetime import datetime
from sqlalchemy import Integer, String, Float, Date, DateTime, Boolean
from sqlalchemy.orm import Mapped, mapped_column, Session
from sqlalchemy.ext.hybrid import hybrid_property
from engine_data import Base, SessionLocal


class Book(Base):
    """Модель книги."""
    __tablename__: str = 'books'

    book_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    count: Mapped[int] = mapped_column(Integer, default=1)
    release_date: Mapped[Date] = mapped_column(Date, nullable=False)
    author_id: Mapped[int] = mapped_column(Integer, nullable=False)

    def __repr__(self):
        """Вывод информации о книге."""
        return (
            f'ID книги - {self.book_id}, название книги - {self.name}, количество - {self.count}'
            f'дата публикации - {self.release_date}, ID автора - {self.author_id}'
        )

    def to_json(self):
        """Преобразование объекта в словарь."""
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


class Author(Base):
    """Модель автора."""
    __tablename__: str = 'authors'

    author_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    surname: Mapped[str] = mapped_column(String, nullable=False)

    def __repr__(self):
        """Вывод информации об авторе."""
        return f'ID автора - {self.author_id}, имя автора - {self.name}, фамилия автора - {self.surname}'

    def to_json(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


class Student(Base):
    """Модель студента."""
    __tablename__: str = 'students'

    student_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    surname: Mapped[str] = mapped_column(String, nullable=False)
    phone: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, nullable=False)
    average_score: Mapped[float] = mapped_column(Float, nullable=False)
    scholarship: Mapped[bool] = mapped_column(Boolean, nullable=False)

    def __repr__(self):
        """Вывод информации о студенте."""
        return (
            f'ID студента - {self.student_id}, имя студента - {self.name}, фамилия студента - {self.surname},'
            f'телефон студента - {self.phone}, почта студента - {self.email}, средний бал - {self.average_score},'
            f'стипендия студента - {self.scholarship}'
        )

    def to_json(self):
        """Преобразование объекта в словарь."""
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

    @classmethod
    def get_students_with_scholarships(cls):
        """Список студентов, которые имеют стипендию."""
        session: Session = SessionLocal()
        try:
            return session.query(Student).filter(Student.scholarship == True).all()
        finally:
            session.close()

    @classmethod
    def get_students_with_high_average_score(cls, score):
        """Список студентов, у которых средний балл выше, чем балл, переданный в метод."""
        session: Session = SessionLocal()
        try:
            return session.query(Student).filter(Student.average_score > score).all()
        finally:
            session.close()


class ReceivingBooks(Base):
    """Модель выдачи книг студентам."""
    __tablename__: str = 'receiving_books'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    book_id: Mapped[int] = mapped_column(Integer, nullable=False)
    student_id: Mapped[int] = mapped_column(Integer, nullable=False)
    date_of_issue: Mapped[DateTime] = mapped_column(DateTime, nullable=False, default=datetime.utcnow)
    date_of_return: Mapped[DateTime] = mapped_column(DateTime, nullable=True)

    def __repr__(self):
        """Вывод информации о выданной книге студенту."""
        return (
            f'ID - {self.id}, ID книги - {self.book_id}, ID студента - {self.student_id},'
            f'дата выдачи - {self.date_of_issue}, дата возврата - {self.date_of_return}'
        )

    def to_json(self):
        """Преобразование объекта в словарь."""
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

    @hybrid_property
    def count_date_with_book(self):
        """Вычисляет количество дней, в течение которых книга находилась у студента."""
        if self.date_of_return:
            return (self.date_of_return - self.date_of_issue).days
        else:
            return (datetime.utcnow() - self.date_of_issue).days
