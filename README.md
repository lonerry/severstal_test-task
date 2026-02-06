## Severstal Tasks API (FastAPI + PostgreSQL + uv)

### Возможности

- **ТЗ**: создать сущность, получить список, получить по id
- **Дополнительно**: обновление (PATCH) и удаление (DELETE)
- **PostgreSQL** база данных
- **Alembic** — миграции базы данных
- **Multi-stage Docker** — компактный prod-образ (~150 MB)
- **Health check** `/health` — проверяет доступность БД
- **Асинхронный стек**: FastAPI + SQLAlchemy Async + asyncpg

### Модель

- **id**: уникальный идентификатор (UUID)
- **title**: название (1-255 символов)
- **status**: `active | completed`
- **created_at**: дата создания (автоматически)
- **updated_at**: дата обновления (автоматически)

### API

- **POST** `/api/v1/tasks` — создать задачу
- **GET** `/api/v1/tasks` — список задач (query: `offset`, `limit`, `status`)
- **GET** `/api/v1/tasks/{task_id}` — получить задачу по UUID
- **PATCH** `/api/v1/tasks/{task_id}` — обновить задачу
- **DELETE** `/api/v1/tasks/{task_id}` — удалить задачу
- **GET** `/health` — healthcheck (проверка БД)
- **Swagger UI**: `/api/v1/docs`

### Структура проекта

```
src/app/
├── api/              # API endpoints (FastAPI routes)
│   ├── routes/       # Роуты (tasks, health)
│   └── deps.py       # Зависимости (dependency injection)
├── core/             # Ядро приложения
│   └── config.py     # Конфигурация (настройки из .env)
├── db/               # Работа с БД
│   ├── session.py    # Сессии SQLAlchemy (async)
│   └── init.py       # Инициализация БД (для тестов)
├── models/           # Модели БД (SQLModel, ORM)
│   └── task.py       # Модель Task
├── schemas/          # Схемы API (Pydantic)
│   └── task.py      # TaskCreate, TaskRead, TaskUpdate
├── repositories/     # Слой доступа к данным
│   └── task_repository.py
├── services/         # Бизнес-логика
│   └── task_service.py
└── main.py           # Точка входа (FastAPI app)
```

### Запуск через Docker (рекомендуется)

1. Скопировать `.env` из `example.env`:

```bash
cp example.env .env
```

2. Запустить контейнеры:

```bash
docker compose up --build
```

Откроется API на `http://localhost:8000` и документация на `http://localhost:8000/api/v1/docs`.

### Локальный запуск (uv)

1. Установить uv (пример для macOS):

```bash
brew install uv
```

2. Установить Python 3.11 (если нужно):

```bash
uv python install 3.11
```

3. Установить зависимости:

```bash
uv sync --python 3.11
```

4. Настроить `.env`:

```bash
cp example.env .env
# Отредактировать .env при необходимости
```

5. Запустить Postgres (через docker-compose только db):

```bash
docker compose up -d db
```

Или использовать локальный PostgreSQL (если установлен через `brew`):

```bash
# Создать БД и пользователя
createdb app
psql -d app -c "CREATE USER app WITH PASSWORD 'app';"
psql -d app -c "GRANT ALL PRIVILEGES ON DATABASE app TO app;"
```

6. Применить миграции:

```bash
uv run alembic upgrade head
```

7. Запустить API:

```bash
uv run uvicorn app.main:app --app-dir src --reload --host 0.0.0.0 --port 8000
```

### Миграции (Alembic)

```bash
# Создать новую миграцию (после изменения модели)
uv run alembic revision --autogenerate -m "describe changes"

# Применить все миграции
uv run alembic upgrade head

# Откатить последнюю
uv run alembic downgrade -1

# Просмотреть текущую версию
uv run alembic current
```

### Тесты

```bash
# Запустить все тесты
uv run pytest

# С подробным выводом
uv run pytest -v

# С покрытием
uv run pytest --cov=app
```

### Линтинг и форматирование

```bash
# Проверка кода (ruff)
uv run ruff check src/

# Автоисправление (ruff)
uv run ruff check --fix src/

# Форматирование (ruff)
uv run ruff format src/

# Проверка типов (mypy)
uv run mypy src/
```

### Переменные окружения

Скопируйте `example.env` в `.env` и настройте:

```bash
DATABASE_URL="postgresql+asyncpg://app:app@localhost:5432/app"
CORS_ORIGINS='["*"]'
POSTGRES_USER=app
POSTGRES_PASSWORD=app
POSTGRES_DB=app
```

### Примеры использования API

**Создать задачу:**

```bash
curl -X POST "http://localhost:8000/api/v1/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy milk", "status": "active"}'
```

**Получить список задач:**

```bash
curl "http://localhost:8000/api/v1/tasks?offset=0&limit=10&status=active"
```

**Получить задачу по ID:**

```bash
curl "http://localhost:8000/api/v1/tasks/{task_id}"
```

**Обновить задачу:**

```bash
curl -X PATCH "http://localhost:8000/api/v1/tasks/{task_id}" \
  -H "Content-Type: application/json" \
  -d '{"status": "completed"}'
```

**Удалить задачу:**

```bash
curl -X DELETE "http://localhost:8000/api/v1/tasks/{task_id}"
```

### Технологии

- **FastAPI** — современный веб-фреймворк
- **SQLModel** — ORM на основе SQLAlchemy и Pydantic
- **PostgreSQL** — реляционная БД
- **asyncpg** — асинхронный драйвер для PostgreSQL
- **Alembic** — миграции БД
- **uv** — быстрый менеджер пакетов Python
- **Docker** — контейнеризация
- **pytest** — тестирование
- **ruff** — линтер и форматтер
- **mypy** — проверка типов

