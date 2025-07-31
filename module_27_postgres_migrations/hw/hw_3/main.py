from sqlalchemy import Integer, String, Boolean, create_engine
from sqlalchemy.orm import declarative_base, Mapped, mapped_column, sessionmaker

engine = create_engine('postgresql://admin2:admin@localhost:5432/test_hw3_db')
Session = sessionmaker(bind=engine)
session = Session()
Base = declarative_base()


class User(Base):
    __tablename__ = 'user'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    surname: Mapped[str] = mapped_column(String(50), nullable=True)
    has_sale: Mapped[bool] = mapped_column(Boolean, default=False)
    patronomic: Mapped[str] = mapped_column(String(50), nullable=True)

    def __repr__(self):
        """Вывод информации о пользователе."""
        return (f'Пользователь {self.id} {self.name or ""} {self.surname or ""} '
                f'{self.has_sale or ""} {self.patronomic or ""}')

    def to_json(self):
        """Преобразование объекта в словарь."""
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


if __name__ == '__main__':
    Base.metadata.create_all(engine)
