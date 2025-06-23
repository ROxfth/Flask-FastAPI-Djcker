from celery import Celery

app = Celery(
    'tasks',
    broker='redis://localhost:6379/0',  # URL брокера сообщений
    backend='redis://localhost:6379/0'  # URL хранилища результатов; можно указать URL брокера
)


@app.task
def add(x, y):
    return x + y
