# MRZ Validator API

FastAPI-сервис для валидации машиносчитываемой зоны (MRZ) паспорта.

## 🚀 Быстрый старт

### Запуск через Docker Compose

```bash
docker-compose up --build
```

Сервис будет доступен по адресу: <http://localhost:8080>

### Локальный запуск

```bash
# Установка зависимостей
uv sync

# Запуск Redis
docker-compose up redis -d

# Запуск сервера
uvicorn main:app --reload
```

Сервис будет доступен по адресу: <http://127.0.0.1:8000>

## POST `'/'`

Протестировать сервис можно через **Swagger UI**, зайдя по адресу `../docs/`

<http://localhost:8080/docs> или <http://127.0.0.1:8000/docs>

Запрос:

```json
{
    "birth_date": "22.08.1977",
    "doc_number": "0525 185673",
    "mrz": "PNRUS<<IVANOV<<IVAN<<IVANOVICH<<<<<<<<<<<<<<\n0521856730RUS7708220M4510220<<<<<<<<<<<<<<44"
}
```

Ответ:

```json
{
  "result": true
}
```

## 🛠 Технологии

- **FastAPI** - веб-фреймворк
- **Pydantic** - валидация данных
- **Redis** - кэширование результатов
- **Docker** - контейнеризация
- **uv** - менеджер зависимостей

## Структура проекта

```text
├── main.py              # Основное приложение
├── models/              # Pydantic модели
│   ├── __init__.py
│   └── models.py
├── tests/               # Тесты
│   ├── __init__.py
│   └── unit_tests.py
├── docker-compose.yml   # Конфигурация Docker
├── Dockerfile           # Образ приложения
├── pyproject.toml       # Зависимости
├── uv.lock              # Файл блокировки зависимостей
└── .flake8              # Конфигурация линтера
```
