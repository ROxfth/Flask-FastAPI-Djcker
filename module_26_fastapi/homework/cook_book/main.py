import crud
import schemas
import models
from typing import Any
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager
from database import async_session, engine


# Функция зависимости для получения сессии
async def get_session() -> AsyncSession:
    async with async_session() as session:
        yield session


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Обработчик жизненного цикла приложения."""
    # создание таблиц при старте и закрытии соединения с базой данных при завершении
    async with engine.begin() as conn:
        await conn.run_sync(models.Base.metadata.create_all)
    yield
    await engine.dispose()


app: FastAPI = FastAPI(
    lifespan=lifespan,
    title='API кулинарной книги.',
    description='API для управления рецептами в кулинарной книге.',
)


@app.post('/recipes', response_model=schemas.RecipeRead, summary='Создание нового рецепта.')
async def create(recipe: schemas.RecipeCreate, session: AsyncSession = Depends(get_session)):
    """Создание нового рецепта в БД."""
    return await crud.create_recipe(session, recipe)


@app.get("/recipes", response_model=list[schemas.RecipeRead], summary='Получение списка рецептов.')
async def read_all(session: AsyncSession = Depends(get_session)):
    """Получение списка всех рецептов, отсортированных по просмотрам и времени приготовления."""
    return await crud.get_all_recipes(session)


@app.get("/recipes/{recipe_id}", response_model=schemas.RecipeDetail, summary='Получение деталей рецепта.')
async def read_one(recipe_id: int, session: AsyncSession = Depends(get_session)):
    """Получение детальной информации о рецепте по его ID."""
    recipe: Any | None = await crud.get_recipe_by_id(session, recipe_id)
    if not recipe:
        raise HTTPException(status_code=404, detail='Рецепт не найден.')
    return recipe
