from sqlalchemy import Column, Integer, ForeignKey, create_engine
from sqlalchemy.orm import relationship, sessionmaker
from sqlalchemy.ext.declarative import declarative_base

engine = create_engine('sqlite:///one_to_one.db')
Session = sessionmaker(bind=engine)
session = Session()
Base = declarative_base()


class Parent(Base):
    """Объект родитель."""
    __tablename__ = 'parent'
    id = Column(Integer, primary_key=True)
    # child_id = Column(Integer, ForeignKey('child.id'))
    child = relationship('Child', back_populates='parent', uselist=False)  # связь один к одному,
    # uselist=False - запрет связи таблиц многие к одному и многие ко многим


class Child(Base):
    """Объект ребенок."""
    __tablename__ = 'child'
    id = Column(Integer, primary_key=True)
    parent_id = Column(Integer, ForeignKey('parent.id'), unique=True)
    parent = relationship('Parent', back_populates='child')


if __name__ == '__main__':
    Base.metadata.create_all(engine)

    parent = Parent()
    session.add(parent)
    session.commit()
    child_one = Child(parent_id=1)
    session.add(child_one)
    session.commit()
    # child_two = Child(parent_id=1)
    # session.add(child_two)
    # session.commit()

    check_parent = session.query(Parent).filter_by(id=1).one()

    print('check')
