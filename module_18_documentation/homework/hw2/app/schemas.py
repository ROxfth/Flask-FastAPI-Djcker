from flasgger import Schema, fields, ValidationError
from marshmallow import validates, post_load
from models import get_book_by_title, Book, Author


def validate_book_title(title: str) -> None:
    """
    Валидация названия книги
    :param title: str - название книги
    """
    if get_book_by_title(title) is not None:
        raise ValidationError(
            'Book with title "{title}" already exists, '
            'please use a different title.'.format(title=title)
        )


class BookSchema(Schema):
    """ Схема книги """
    book_id: int = fields.Int(dump_only=True)
    title: str = fields.Str(required=True)
    author: int = fields.Int(required=True)

    @validates('title')
    def validate_title(self, title: str) -> None:
        validate_book_title(title)

    @post_load
    def create_book(self, data: dict, **kwargs) -> Book:
        return Book(**data)


class AuthorSchema(Schema):
    """ Схема автора """
    author_id: int = fields.Int(dump_only=True)
    first_name: str = fields.Str(required=True)
    last_name: str = fields.Str(required=True)
    middle_name: str = fields.Str()

    @post_load
    def create_author(self, data: dict, **kwargs) -> Author:
        return Author(**data)


class BookPatchSchema(Schema):
    """ Схема для метода PATCH """
    title: str = fields.Str(required=False)
    author: int = fields.Int(required=False)

    @validates('title')
    def validate_title(self, title: str) -> None:
        validate_book_title(title)
