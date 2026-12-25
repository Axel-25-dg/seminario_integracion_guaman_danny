# ShopAPI - FastAPI Edition

Autor: Danny Guaman Pillajo

API REST construida con FastAPI y SQLAlchemy siguiendo Clean Architecture.
Conserva el contrato de ShopAPI para aplicaciones React Native, Flutter y Kotlin.

## Tecnologias

- Python 3.12
- FastAPI
- SQLAlchemy
- Pydantic Settings
- Alembic
- PostgreSQL / SQLite
- JWT, bcrypt y SMTP
- Docker Compose

## Instalacion local

```bash
uv sync
cp .env.example .env
```

Configura al menos `DATABASE_URL` y `SECRET_KEY` en `.env`.

```bash
uv run uvicorn app.main:app --reload
```

Documentacion interactiva:

- Swagger: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Migraciones

```bash
uv run alembic upgrade head
uv run alembic check
```

## Pruebas

```bash
uv run pytest tests/test_contract.py -v
uv run pytest tests/ -q
```

## Docker

```bash
docker compose up -d --build
docker compose exec api uv run alembic upgrade head
docker compose ps
docker compose down
```

El despliegue usa PostgreSQL 16 y el volumen `shopapi_pgdata`.

## Arquitectura

La organizacion completa de capas, carpetas y principios SOLID esta documentada
en [ARCHITECTURE.md](ARCHITECTURE.md).

## Checkpoints

- `FASTAPI-SHOPAPI-09-CRUD-CATEGORIES`
- `FASTAPI-SHOPAPI-10-CRUD-PRODUCTS`
- `FASTAPI-SHOPAPI-11-ORDERS`
- `FASTAPI-SHOPAPI-12-ADMIN-ORDERS`
- `FASTAPI-SHOPAPI-13-USER-PROFILE`
- `FASTAPI-SHOPAPI-14-ADMIN-USERS`
- `FASTAPI-SHOPAPI-15-EMAIL-NOTIFICATIONS`
- `FASTAPI-SHOPAPI-16-CONTRACT-TEST`
- `FASTAPI-SHOPAPI-17-DEPLOYMENT`
- `FASTAPI-SHOPAPI-18-FINAL-DOCS`

Tutorial de referencia:
https://francisco-higuera.site/tutorials/shopapi-en-fastapi