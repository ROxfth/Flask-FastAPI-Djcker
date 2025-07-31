import time
import psycopg2
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models import User, Base

DB_URL: str = 'postgresql+psycopg2://admin:admin@postgres_container:5432/my_postgres_db'
RAW_URL: str = 'dbname=my_postgres_db user=admin password=admin host=postgres_container port=5432'

for i in range(10):
    try:
        conn = psycopg2.connect(RAW_URL)
        conn.close()
        break
    except psycopg2.OperationalError:
        time.sleep(2)
else:
    exit(1)

engine = create_engine(DB_URL, echo=True)

data_users: list[User] = [
    User(name='Ян', surname='Иванов'),
    User(name='Анна', surname='Иванова'),
    User(name='Антон', surname='Петров'),
    User(name='Роман', surname='Сидоров'),
]


def init_db():
    """Инициализация базы данных."""
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add_all(data_users)
        session.commit()


if __name__ == '__main__':
    init_db()
