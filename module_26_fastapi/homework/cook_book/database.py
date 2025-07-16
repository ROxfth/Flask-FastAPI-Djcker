from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base

# URL базы данных для асинхронного подключения SQLite
DATABASE_URL: str = 'sqlite+aiosqlite:///./cook_book.db'

# Создание асинхронного движка SQLAlchemy
engine = create_async_engine(
    DATABASE_URL,
    echo=True  # включение логирования SQL-запросов для отладки
)

async_session: sessionmaker = sessionmaker(
    bind=engine,
    expire_on_commit=False,  # отключает истечение срока действия объектов после коммита
    class_=AsyncSession  # использует асинхронную сессию
)

# # Создание экземпляра асинхронной сессии
# session = async_session()

# Базовый класс для декларативных моделей SQLAlchemy
Base = declarative_base()
