from sqlalchemy import Integer, String, Boolean, JSON, ARRAY, ForeignKey, create_engine
from sqlalchemy.orm import relationship, declarative_base, Mapped, mapped_column, sessionmaker

Base = declarative_base()
engine = create_engine('postgresql+psycopg2://admin:admin@localhost/skillbox_db')
Session = sessionmaker(bind=engine)
session = Session()


class Coffee(Base):
    """Модель, представляющая сорт кофе."""
    __tablename__ = 'coffee'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    category: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(String(200))
    reviews: Mapped[list[str]] = mapped_column(ARRAY(String))

    def __repr__(self):
        """Вывод информации о кофе."""
        return f'Кофе {self.title}'

    def to_json(self):
        """Преобразование объекта в словарь."""
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


class User(Base):
    """Модель, представляющая пользователя, предпочитающего кофе."""
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    has_sale: Mapped[bool] = mapped_column(Boolean, default=False)
    address: Mapped[dict] = mapped_column(JSON)
    coffee_id: Mapped[int] = mapped_column(Integer, ForeignKey('coffee.id'))
    coffee: Mapped['Coffee'] = relationship('Coffee', backref='users')

    def __repr__(self):
        """Вывод информации о пользователе."""
        return f'Пользователь {self.name}'

    def to_json(self):
        """Преобразование объекта в словарь."""
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}
