import models
import schemas
from fastapi import FastAPI
from contextlib import asynccontextmanager
from sqlalchemy.future import select
from database import engine, async_session

app: FastAPI = FastAPI()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Обработчик жизненного цикла приложения."""
    # Startup: создание таблиц
    async with engine.begin() as conn:
        await conn.run_sync(models.Base.metadata.create_all)
    yield
    # Shutdown: закрытие сессии и движка
    async with async_session() as session:
        await session.close()
    await engine.dispose()


app = FastAPI(lifespan=lifespan)


@app.post('/books/', response_model=schemas.BookOut)  # response_model - указываем тип, что возвращает зндпоинт
# возвращает класс BookOut
async def books(book: schemas.BookIn) -> models.Book:
    """Создаёт новую книгу в базе данных."""
    async with async_session() as session:
        async with session.begin():
            new_book = models.Book(**book.dict())
            session.add(new_book)
        return new_book


@app.get('/books/', response_model=list[schemas.BookOut])  # список класса BookOut
async def books() -> list[models.Book]:
    """Получает список всех книг из базы данных."""
    async with async_session() as session:
        res = await session.execute(select(models.Book))
        return res.scalars().all()
