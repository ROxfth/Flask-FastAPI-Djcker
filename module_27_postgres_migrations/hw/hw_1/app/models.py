from sqlalchemy.orm import declarative_base, Mapped, mapped_column
from sqlalchemy import Integer, String

Base = declarative_base()


class User(Base):
    """Модель создания пользователя."""
    __tablename__: str = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    surname: Mapped[str] = mapped_column(String(100), nullable=False)

    def __repr__(self):
        """Вывод информации о пользователе."""
        return f'ID пользователя - {self.id}, имя пользователя - {self.name}, фамилия пользователя - {self.surname}'

    def to_json(self):
        """Преобразование объекта в словарь."""
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}
