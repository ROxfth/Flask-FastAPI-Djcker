from sqlalchemy import Column, String, Integer, Text
from database import Base


class Recipe(Base):
    """Модель SQLAlchemy для таблицы рецептов."""
    __tablename__ = 'recipes'
    id: int = Column(Integer, primary_key=True, index=True)
    title: str = Column(String, index=True, nullable=False)
    views: int = Column(Integer, default=0)
    cooking_time: int = Column(Integer, nullable=False)
    ingredients: str = Column(Text, nullable=False)
    description: str = Column(Text, nullable=False)
