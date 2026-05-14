# FAPI_KR4

Контрольная работа №4 по дисциплине «Технологии разработки серверных приложений».

Проект выполнен на FastAPI. Задания разложены по отдельным папкам:

```text
FAPI_KR4/
├── 9.1
├── 10.1
├── 10.2
├── 11.1
│   ├── main.py
│   └── tests
├── 11.2
│   ├── main.py
│   └── tests
├── .env.example
├── .gitignore
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Установка зависимостей

```bash
python -m venv .venv
```

Windows PowerShell:

```bash
.\.venv\Scripts\Activate.ps1
```

Установка зависимостей:

```bash
python -m pip install -r requirements.txt
```

## Задание 9.1 — Alembic и миграции

В задании используется SQLite, SQLAlchemy и Alembic.

Сначала перейти в папку задания:

```bash
cd 9.1
```

Применить миграции:

```bash
python -m alembic upgrade head
```

Добавить две записи в таблицу products:

```bash
python seed_products.py
```

Запустить приложение:

```bash
python -m uvicorn main:app --reload
```

Проверка:

```bash
curl http://127.0.0.1:8000/products
```

Важно: таблица products создаётся через Alembic-миграции. В коде нет обхода через `Base.metadata.create_all()`.

## Задание 10.1 — пользовательская обработка ошибок

```bash
cd 10.1
python -m uvicorn main:app --reload
```

Проверка кастомной ошибки возраста:

```bash
curl http://127.0.0.1:8000/check-age/15
```

Проверка ошибки отсутствующего ресурса:

```bash
curl http://127.0.0.1:8000/items/999
```

## Задание 10.2 — ошибки валидации

```bash
cd 10.2
python -m uvicorn main:app --reload
```

Проверка валидных данных:

```bash
curl -X POST http://127.0.0.1:8000/users \
-H "Content-Type: application/json" \
-d '{"username":"student","age":20,"email":"student@example.com","password":"12345678"}'
```

Проверка невалидных данных:

```bash
curl -X POST http://127.0.0.1:8000/users \
-H "Content-Type: application/json" \
-d '{"username":"student","age":16,"email":"bad-email","password":"123"}'
```

## Задание 11.1 — тесты через pytest и TestClient

Код и тесты задания находятся внутри папки `11.1`.

Запуск всех тестов из корня проекта:

```bash
python -m pytest
```

Запуск только тестов 11.1:

```bash
python -m pytest 11.1/tests
```

## Задание 11.2 — асинхронные тесты

Код и тесты задания находятся внутри папки `11.2`.

В тестах используются:

- pytest-asyncio;
- httpx.AsyncClient;
- ASGITransport;
- Faker.

Запуск только тестов 11.2:

```bash
python -m pytest 11.2/tests
```

## Полная проверка проекта

Из корня проекта:

```bash
python -m pytest
```

Ожидаемый результат: все тесты проходят.

## Переменные окружения

В проекте реальные переменные окружения не требуются. Файл `.env.example` добавлен как пример оформления. Файл `.env` добавлен в `.gitignore`.
