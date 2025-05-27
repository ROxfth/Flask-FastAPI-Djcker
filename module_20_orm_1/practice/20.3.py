# #  1 классический метод для модели бд
# if __name__ == '__main__':
#     from sqlalchemy import Table, MetaData, create_engine, Column, Integer, String
#     from sqlalchemy.orm import sessionmaker, registry, mapper
#
#     engine = create_engine('sqlite:///20_2.db')
#     Session = sessionmaker(bind=engine)
#     session = Session(bind=engine)
#
#     metadata = MetaData()
#
#     users = Table('users', metadata,
#                   Column('id', Integer, primary_key=True),  # primary_key=True + автозаполнение
#                   Column('name', String(16), nullable=False),
#                   Column('email', String(60)),
#                   Column('login', String(50), nullable=False))
#
#
#     class User:
#         def __init__(self, name, email, login):
#             self.name = name
#             self.email = email
#             self.login = login
#
#         def __repr__(self):  # выполняет функцию принта
#             return f'{self.name}, {self.email}, {self.login}'
#
#     mapper_registry = registry()
#     mapper_registry.map_imperatively(User, users)  # объединяет User и users
#     metadata.create_all(bind=engine)  # проверяет наличие таблиц в бд, при их отсутствии создаст их


#  2 деклоративный метод для модели бд
if __name__ == '__main__':
    from sqlalchemy import create_engine, Column, Integer, String, Index
    from sqlalchemy.orm import sessionmaker, declarative_base
    from sqlalchemy.exc import NoResultFound, MultipleResultsFound

    engine = create_engine('sqlite:///20_2.db')
    Session = sessionmaker(bind=engine)
    session = Session(bind=engine)

    Base = declarative_base()  # объединяет в себе User и users в один класс

    class User(Base):
        __tablename__ = 'user'
        # задание параметров конфигурации
        # __table_args__ = {'schema': 'some_schema'}  # может быть в виде словаря или кортежа
        __table_args__ = (Index('email_index', 'email'),)  # может быть в виде словаря или кортежа

        id = Column(Integer, primary_key=True)
        name = Column(String(16), nullable=False)
        email = Column(String(60))
        login = Column(String(50), nullable=False)

        def __repr__(self):
            """
            Метод __repr__ в Python — это специальный метод, который используется для представления объекта
            в виде строки. Он вызывается встроенными функциями, такими как print(), str(), а также при отображении
            объекта в интерактивной консоли (например, в REPL или Jupyter Notebook).

            Зачем нужен метод __repr__
            1. Отладка:
            Метод __repr__ полезен при отладке, так как он позволяет быстро понять, что находится внутри объекта.
            Например, если вы выводите список пользователей, то вместо непонятного
            <__main__.User object at 0x7f8b1c2b3d90> вы увидите читаемую информацию о каждом пользователе.

            2. Логирование:
            При логировании объектов метод __repr__ помогает выводить полезную информацию в логах.

            3. Интерактивная работа:
            В интерактивной консоли (например, в Python REPL или Jupyter Notebook) объекты автоматически выводятся с
            использованием __repr__.
            """
            return f'{self.name}, {self.email}, {self.login}'

        @classmethod
        def get_all_users(cls):
            # session.query - этот метод возвращает все, что является оператором SELECT, .all() - метод, возвращает
            # результаты в этом запросе в виде списка
            return session.query(User).all()

        @classmethod
        def get_by_email(cls, email: str):
            try:
                user = session.query(User).filter(User.email == email).one()
                return user
            except NoResultFound:
                print(f'Пользователь с  {email} существует')
            except MultipleResultsFound:
                print('Ошибка уникальности индекса.')


    Base.metadata.create_all(bind=engine)  # проверяет наличие таблиц в бд, при их отсутствии создаст их
