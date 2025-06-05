from sqlalchemy import Column, Integer, ForeignKey, create_engine, Table
from sqlalchemy.orm import relationship, sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Mapped, mapped_column

engine = create_engine('sqlite:///21.2_many_to_many.db')
Session = sessionmaker(bind=engine)
session = Session()
Base = declarative_base()

# интеграционная таблица в обычном стиле
integration_table = Table(
    'integration', Base.metadata,
    Column('parent_id', ForeignKey('parent.id'), primary_key=True),
    Column('child_id', ForeignKey('children.id'), primary_key=True)
)


# # интеграционная таблица в декларативном стиле
# class Integration(Base):
#     """Вспомогательная таблица для связи Parent и Child."""
#     __tablename__ = 'integration'
#     parent_id: Mapped[int] = mapped_column(ForeignKey('parent.id'), primary_key=True)
#     child_id: Mapped[int] = mapped_column(ForeignKey('children.id'), primary_key=True)


class Parent(Base):
    """Объект родитель."""
    __tablename__ = 'parent'
    id = Column(Integer, primary_key=True)
    # двунаправленная связь
    children = relationship(
        'Child',
        secondary=integration_table,
        back_populates='parents'
    )


class Child(Base):
    """Объект ребенок."""
    __tablename__ = 'children'
    id = Column(Integer, primary_key=True)
    parents = relationship(
        'Parent',
        secondary=integration_table,
        back_populates='children'
    )


if __name__ == '__main__':
    Base.metadata.create_all(engine)
    father = Parent()
    mother = Parent()

    son = Child()
    daughter = Child()

    # добавим отцу детей
    # children - коллекция детей
    father.children.extend([son, daughter])

    # обратная ситуация - добавим сыну и дочери маму (при двунаправленной связи)
    son.parents.append(mother)
    daughter.parents.append(mother)

    session.add(father)
    session.add(mother)
    session.add(son)
    session.add(daughter)
    session.commit()

    my_parents = session.query(Parent).all()
    my_children = session.query(Child).all()

    m_t_m_data = session.query(integration_table).all()

    father.children.remove(daughter)  # удаление дочери из таблицы

    # session.delete(son)  # если есть связь через relationship у детей с родителями - то все хорошо, но если связь
    # relationship определена только у родителей - объект Child не будет знать, что ему нужно произвести удаление в
    # integration_table таблице(удаление не произойдет)

    print('for debug')

