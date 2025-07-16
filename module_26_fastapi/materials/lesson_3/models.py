from sqlalchemy import Column, String, Integer

from database import Base


class Book(Base):
    __tablename__ = 'Book'
    id: int = Column(Integer, primary_key=True, index=True)
    title: str = Column(String, index=True)
    author: str = Column(String, index=True)
