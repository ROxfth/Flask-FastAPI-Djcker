from sqlalchemy import Column, Integer, ForeignKey, create_engine
from sqlalchemy.orm import relationship, sessionmaker, joinedload
from sqlalchemy.ext.declarative import declarative_base

engine = create_engine('sqlite:///lazy.db', echo=True)
Session = sessionmaker(bind=engine)
session = Session()
Base = declarative_base()


class Parent(Base):
    __tablename__ = 'parent'
    id = Column(Integer, primary_key=True)

    # lazy='select' - ленивая загрузка
    # lazy='joined' - 1-я жадная загрузка(для объединения таблиц применяется оператор join)
    # lazy='subquery' - 2-я жадная загрузка(для объединения таблиц применяется оператор select)
    # lazy='selectin' - 3-я жадная загрузка(для объединения таблиц применяется оператор select используя ключ in(в in
    #       передаются все идентификаторы первого запроса))
    # lazy='raise' - отсутствие загрузки - выдаст ошибку при обращении к детям
    # lazy='raise' - отсутствие загрузки - выдаст ошибку при обращении к детям
    # lazy='noload' - отсутствие загрузки - выдаст пустой список(если много детей)
    #       или None(если обращение один к одному) при обращении к детям
    children = relationship("Child", lazy='select')


class Child(Base):
    __tablename__ = 'child'
    id = Column(Integer, primary_key=True)
    parent_id = Column(Integer, ForeignKey('parent.id'))


if __name__ == '__main__':
    Base.metadata.create_all(engine)

    parent = Parent()
    session.add(parent)
    child_one = Child(parent_id=1)
    child_two = Child(parent_id=1)
    session.add(child_one)
    session.add(child_two)
    session.commit()

    print('запрос родителя')
    my_parent = session.query(Parent).first()

    print('запрос детей')
    my_children = my_parent.children
    for c in my_children:
        print(c)

    print('custom lazy')
    #  кастомная загрузка joinedload использует lazy='joined' и в него передаем детей определенных через relationship
    q = session.query(Parent).options(joinedload(Parent.children)).all()

    print('end')
