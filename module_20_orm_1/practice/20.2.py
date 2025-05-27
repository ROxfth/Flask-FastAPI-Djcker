if __name__ == '__main__':
    # # обычно engine и connection не используют
    #
    # from sqlalchemy import create_engine, text
    #
    # engine = create_engine("sqlite:///20_2.db")  # создание объекта engine
    # with engine.connect() as connection:  # подключение к бд
    #     sql = text(
    #         """
    #         CREATE TABLE IF not EXISTS users (
    #         id integer PRIMARY KEY,
    #         name text NOT NULL)"""
    #     )  # создание таблицы
    #
    #     connection.execute(sql)
    #
    #     insert_sql = text("""INSERT INTO users(name) values('Nikita')""")
    #     connection.execute(insert_sql)
    #     connection.commit()
    #
    #     filter_query = text("SELECT * FROM users WHERE id=:user_id")
    #     cursor = connection.execute(filter_query, dict(user_id=1))
    #
    #     res = cursor.fetchone()
    #     print(res)

    # создание сесcии
    # используют sessionmaker из sqlalchemy.orm

    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker

    engine = create_engine("sqlite:///20_2.db")
    Session = sessionmaker(bind=engine)
    session = Session()
