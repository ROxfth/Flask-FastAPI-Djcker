from pydantic import BaseModel


class BaseBook(BaseModel):
    """Базовая модель для книги."""
    title: str
    author: str


class BookIn(BaseBook):
    """Схема для ввода данных о книге."""
    pass


class BookOut(BaseBook):
    """Схема для вывода данных о книге, включая ID."""
    id: int

    class Config:  # спец класс говорит что, этот клас будет использоваться для сериализации(преобразования) модели орм
        """Конфигурация Pydantic для поддержки сериализации ORM-объектов."""
        from_attributes = True
