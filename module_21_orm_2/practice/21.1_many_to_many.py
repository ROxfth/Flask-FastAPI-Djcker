from sqlalchemy import Column, Integer, ForeignKey, create_engine, Table
from sqlalchemy.orm import relationship, sessionmaker
from sqlalchemy.ext.declarative import declarative_base

engine = create_engine('sqlite:///many_to_many.db')
Session = sessionmaker(bind=engine)
session = Session()
Base = declarative_base()

integration_table = Table(
    'integration', Base.metadata,
    Column('parent_id', ForeignKey('parent.id'), primary_key=True),
    Column('child_id', ForeignKey('child.id'), primary_key=True)
)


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
    __tablename__ = 'child'
    id = Column(Integer, primary_key=True)
    parents = relationship(
        'Parent',
        secondary=integration_table,
        back_populates='children'
    )


if __name__ == '__main__':
    Base.metadata.create_all(engine)

    parent = Parent()
    session.add(parent)
    session.commit()
    child_one = Child()
    child_two = Child()
    parent.children.append(child_one)  # Привязываем объект к родителю
    parent.children.append(child_two)
    session.add(parent)
    session.commit()

    my_children = session.query(Child).all()
    my_parent = session.query(Parent).first()

    print('ok')
