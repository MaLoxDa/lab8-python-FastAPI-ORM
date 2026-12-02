# FastAPI + ORM

API для учёта пользователей и их ролей: FastAPI, SQLAlchemy, Alembic, PostgreSQL.

## Состав проекта

- `models.py` — модели таблиц `roles` и `users` и связь между ними
- `config.py` — настройки подключения к базе данных и получение сессии
- `response_models.py` — модели ответов API
- `api.py` — приложение FastAPI с методами GET, POST, PUT, DELETE
- `alembic/` — миграции базы данных

## Установка

```bash
poetry install
```

Строка подключения задаётся в файле `alembic.ini` и в классе `DBSettings` файла `config.py`,
её также можно переопределить переменной окружения `DB_URL`.

## Миграции

```bash
alembic revision --autogenerate -m "users and roles"
alembic upgrade head
```

## Запуск

```bash
python api.py
```

Приложение поднимается на `http://127.0.0.1:8000`, документация Swagger — на `http://127.0.0.1:8000/docs`.

## Методы API

| Метод  | Адрес              | Параметры                  |
| ------ | ------------------ | -------------------------- |
| GET    | `/users/{user_id}` | —                          |
| POST   | `/users`           | `name`, `role`             |
| PUT    | `/users/{user_id}` | `name`, `role`             |
| DELETE | `/users/{user_id}` | —                          |
