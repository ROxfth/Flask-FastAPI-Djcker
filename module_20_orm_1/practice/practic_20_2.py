from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, DateTime, func
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from sqlalchemy.ext.hybrid import hybrid_property
from datetime import datetime
from sqlalchemy.sql import expression

# 1. Настройка подключения к БД
engine = create_engine("sqlite:///:memory:")  # Используем in-memory SQLite для примера

# 2. Базовый класс для моделей
Base = declarative_base()


# 3. Определение моделей (сущностей)
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String)

    posts = relationship("Post", back_populates="user", cascade="all, delete-orphan")
    comments = relationship("Comment", back_populates="user", cascade="all, delete-orphan")

    @hybrid_property
    def name_upper(self):
        return self.name.upper()

    @name_upper.expression
    def name_upper(cls):
        return expression.func.upper(cls.name)

    @hybrid_property
    def short_name(self):
        parts = self.name.split(" ")
        if len(parts) == 1:
            return self.name
        else:
            return f"{parts[0]} {parts[-1][0]}."

    @short_name.setter
    def short_name(self, value):
        parts = value.split(" ")
        if len(parts) == 1:
            self.name = value
        elif len(parts) == 2:
            self.name = f"{parts[0]} {parts[1][0:1]}."
        else:
            raise ValueError("Name must have one or two parts")


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String)
    content = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="posts")
    comments = relationship("Comment", back_populates="post", cascade="all, delete-orphan")

    @hybrid_property
    def short_title(self):
        if len(self.title) > 20:
            return self.title[:20] + "..."
        else:
            return self.title

    @short_title.setter
    def short_title(self, value):
        if len(value) > 20:
            self.title = value[:20] + "..."
        else:
            self.title = value

    @hybrid_property
    def created_at_day(self):
        return self.created_at.strftime("%Y-%m-%d")

    @created_at_day.expression
    def created_at_day(cls):
        return expression.func.date(cls.created_at)


class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True)
    post_id = Column(Integer, ForeignKey("posts.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    text = Column(String)

    post = relationship("Post", back_populates="comments")
    user = relationship("User", back_populates="comments")


# 4. Создание таблицы
Base.metadata.create_all(engine)

# 5. Создание сессии
Session = sessionmaker(bind=engine)
session = Session()

# 6. Пример использования
# Создание пользователя
user1 = User(name="John Doe")
user2 = User(name="Jane Smith")
session.add_all([user1, user2])
session.commit()

# Создание постов
post1 = Post(user=user1, title="First Post", content="This is my first post.")
post2 = Post(user=user1, title="Second Post with a very very long title", content="This is my second post.")
post3 = Post(user=user2, title="Jane's Post", content="Hello world!")
session.add_all([post1, post2, post3])
session.commit()

# Создание комментариев
comment1 = Comment(user=user1, post=post1, text="Great post!")
comment2 = Comment(user=user2, post=post1, text="I agree.")
session.add_all([comment1, comment2])
session.commit()

# Получение данных через гибридные свойства
print("Users:")
for user in session.query(User).all():
    print(f"  User ID: {user.id}, Name: {user.name}, Short Name: {user.short_name}, Name upper: {user.name_upper}")

print("Posts:")
for post in session.query(Post).all():
    print(
        f"  Post ID: {post.id}, Title: {post.title}, Short Title: {post.short_title}, Created at day: {post.created_at_day}")

# Изменение данных через гибридные свойства
user1.short_name = "John D."
post1.short_title = "First Post changed"
session.commit()

print("Users After:")
for user in session.query(User).all():
    print(f"  User ID: {user.id}, Name: {user.name}, Short Name: {user.short_name}")

print("Posts after:")
for post in session.query(Post).all():
    print(
        f"  Post ID: {post.id}, Title: {post.title}, Short Title: {post.short_title}, Created at day: {post.created_at_day}")

from sqlalchemy import select

# Фильтрация по name_upper
users = session.execute(select(User).where(User.name_upper == "JANE SMITH")).scalars().all()
for user in users:
    print(f"User with upper case name: {user.name}")

# Фильтрация по created_at_day
posts = session.execute(select(Post).where(Post.created_at_day == str(datetime.utcnow().date()))).scalars().all()
for post in posts:
    print(f"Posts created today {post.title}")

session.close()