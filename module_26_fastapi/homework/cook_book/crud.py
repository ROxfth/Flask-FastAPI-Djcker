import models
import schemas
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


async def create_recipe(session: AsyncSession, recipe: schemas.RecipeCreate) -> models.Recipe:
    """
    Создание нового рецепта в БД.

    :param session: AsyncSession - асинхронная сессия SQLAlchemy.
    :param recipe: schemas.RecipeCreate - данные рецепта для создания.
    :return: models.Recipe - созданный объект рецепта.
    """
    new_recipe = models.Recipe(**recipe.model_dump())
    session.add(new_recipe)
    await session.commit()
    await session.refresh(new_recipe)
    return new_recipe


async def get_all_recipes(session: AsyncSession) -> list[models.Recipe]:
    """
    Получение списка всех рецептов, отсортированных по просмотрам и времени.

    :param session: AsyncSession - асинхронная сессия SQLAlchemy.
    :return: list[models.Recipe] - список всех рецептов.
    """
    stmt = select(models.Recipe).order_by(
        models.Recipe.views.desc(),
        models.Recipe.cooking_time.asc()
    )
    result = await session.execute(stmt)
    return list(result.scalars().all())


async def get_recipe_by_id(session: AsyncSession, recipe_id: int) -> models.Recipe | None:
    """
    Получение рецепта по его ID и увеличение счетчика просмотров.
    :param session: AsyncSession - асинхронная сессия SQLAlchemy.
    :param recipe_id: int - ID рецепта.
    :return: models.Recipe | None - объект рецепта или ничего, если рецепт не найден.
    """
    recipe = await session.get(models.Recipe, recipe_id)
    if recipe:
        recipe.views += 1
        await session.commit()
        await session.refresh(recipe)
    return recipe
