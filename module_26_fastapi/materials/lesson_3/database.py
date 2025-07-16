from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
# from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, declarative_base

# URL базы данных для асинхронного подключения SQLite
DATABASE_URL: str = 'sqlite+aiosqlite:///./app.py.db'

# Создание асинхронного движка SQLAlchemy
engine = create_async_engine(  # создаем асинхронный engine
    DATABASE_URL,
    echo=True  # Включает логирование SQL-запросов для отладки
)
# expire_on_commit=False will prevent attributes from being expired
# after commit.
async_session: sessionmaker = sessionmaker(
    engine,
    expire_on_commit=False,  # Отключает истечение срока действия объектов после коммита
    class_=AsyncSession  # Использует асинхронную сессию
)

# Создание экземпляра асинхронной сессии
session = async_session()

# Базовый класс для декларативных моделей SQLAlchemy
Base = declarative_base()
