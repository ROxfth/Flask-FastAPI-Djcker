from fastapi import FastAPI, Path, Query, Body
from pydantic import Field, BaseModel, conint

import uvicorn

app = FastAPI()


@app.get('/async')
async def hello_async() -> dict[str, str]:
    return {'message': 'Hello async World'}
    # для запуска в терминале cd - перейти в папку cd module_26_fastapi/materials/lesson_2
    # uvicorn main:app --reload ------ main:app - запуск ASGI приложения, --reload - ключ перезагружает сервер при любом
    # изменении в файле main.py


@app.get('/sync')
def hello_async() -> dict[str, str]:
    return {'message': 'Hello sync World'}


@app.get('/hello/{who}')
async def say_hello(  # валидация
    who: int = Path(  # Path - первый обязательный параметр
        ...,  # ... - элепсис - объект, кот исп вместо ключевого слова Path(или строки док-ции) в пустом теле ф-и,
        # чтобы подчеркнуть что значение не важно или его нет
        title='Идентификатор пользователя, которому отправить сообщение.',  # смс для док-и
        ge=0,  # от 0
        le=4,  # до 4-х
    ),
    message: str = Query(  # Query - второй обязательный параметр
        None,  # ничего не передаем
        title='Скажите пользователю что-нибудь приятное. Не будьте высокомерным (не используйте заглавные буквы)',  #
        # смс для док-и в swagger
        regex='^[a-z0-9_\-]+$'  # re выраж-е, проверяющее, что смс не содержит капслока
    )
):
    fake_users_db = {1: 'admin', 2: 'John'}
    user = fake_users_db.get(who, 'username')
    return {'message': f'{message}, {user}'}


# http://127.0.0.1:8000/docs - встроенный swagger FAST API
# http://127.0.0.1:8000/redoc - дополнительный swagger FAST API с другой оболочкой
class Author(BaseModel):
    name: str | None = Field(
        None,  # поле name может быть пустым
        title='ФИО автора',
    )
    born_year: conint(lt=2015) = Field(
        ...,  # дефолтные значения для поля name, не может быть пустым
        title='Дата рождения.',
        # lt=2015,  # авторы с датой рождения ранее 2015 года
        description='Только античные (до 500) или современные (с 2000) авторы.',
    )

    # Валидация в методе __init__
    def __init__(self, **data):
        super().__init__(**data)
        if 500 <= self.born_year < 2000:
            raise ValueError('Допустимы только античные (до 500) и современные (с 2000) авторы.')


class Book(BaseModel):
    title: str = Field(
        ...,
        title='Полное название книги.',
        min_length=3,  # мин символов
        max_length=100,  # макс символов
    )
    author: Author = Field(
        ...,
        title='Схема для автора.'
    )
    text: str = Field(
        None,
        title='Описание книги'
    )


@app.post('/books')  # 2 роута для различных запросов
@app.post('/books/{idx}')
async def post_book(
    book: Book,
    publisher: str | None = Body(...),
    idx: int = None,
):
    publisher_message = f'Дата публикации {publisher}' if publisher else ''
    return {
        'message': f'{book.author.name} написал замечательную книгу!'
                   + publisher_message
                   + f'. Я обязательно прочту книгу {book.title}!'
    }
