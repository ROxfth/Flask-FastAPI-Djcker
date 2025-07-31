"""docker run --name skillbox-postgres --rm -e POSTGRES_USER=postgres -e
POSTGRES_PASSWORD=postgres -e PGDATA=/var/lib/postgresql/data/pgdata -v
/tmp:/var/lib/postgresql/data -p 5432:5432 -it postgres"""  # в терминале - развертывание postgreSQL через докер, нужно писать в одну строку

"docker exec -it skillbox-postgres /bin/sh"  # Контейнер запущен и готов для входных соединений по порту 5432. Чтобы
# зайти в терминал для работы с СУБД, нужно запустить ещё одну команду внутри PostgreSQL-контейнера

"psql -U postgres"  # С помощью команды psql можно подключиться к СУБД под юзером postgres.
# Команда psql — терминальный клиент для работы с PostgreSQL. Она
# позволяет интерактивно вводить запросы, передавать их в PostgreSQL и
# видеть результаты


# через docker-compose
'docker compose up'  # запуск через терминал(из папки с docker-compose.yaml файлом)
