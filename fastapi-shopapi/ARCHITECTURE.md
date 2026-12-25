# Arquitectura - ShopAPI (FastAPI edition)

Clean Architecture (Uncle Bob), cuatro anillos y regla de dependencia estricta:
el codigo solo puede importar hacia adentro.

```text
Frameworks & Drivers
 app/infrastructure/  SQLAlchemy, JWT, bcrypt, SMTP, archivos
 app/presentation/    FastAPI: routers, schemas y composition root
        |
        v
Use Cases
 app/application/use_cases/
        |
        v
Entities
 app/domain/entities/
 app/domain/repositories/
 app/domain/services/
 app/domain/exceptions.py
```

Verificable con:

```bash
grep -rn "from app.infrastructure\|from app.presentation" app/domain/ app/application/
```

El comando no debe devolver resultados.

## Mapa de carpetas

| Carpeta | Anillo | Contiene |
|---|---|---|
| `app/domain/entities/` | Entities | Entidades y reglas puras del dominio |
| `app/domain/repositories/` | Entities | Puertos abstractos de persistencia |
| `app/domain/services/` | Entities | Puertos de seguridad, correo, almacenamiento y funciones del dominio |
| `app/domain/exceptions.py` | Entities | Errores de negocio independientes de HTTP |
| `app/application/use_cases/` | Use Cases | Casos de uso con `execute()` |
| `app/infrastructure/persistence/` | Interface Adapters | Repositorios SQLAlchemy y mappers ORM-entidad |
| `app/infrastructure/security/` | Interface Adapters | Implementaciones de JWT y bcrypt |
| `app/infrastructure/email/` | Interface Adapters | Implementacion de envio de correo |
| `app/infrastructure/storage/` | Interface Adapters | Almacenamiento local de imagenes |
| `app/infrastructure/db/` | Frameworks & Drivers | Motor, sesion y modelos de base de datos |
| `app/presentation/api/routers/` | Interface Adapters | Controllers HTTP de FastAPI |
| `app/presentation/api/schemas/` | Interface Adapters | Contratos Pydantic de entrada y salida |
| `app/presentation/api/dependencies.py` | Composition Root | Conexion de puertos e implementaciones |
| `app/presentation/api/mappers.py` | Interface Adapters | Traduccion entre dominio y respuestas HTTP |
| `app/presentation/api/error_handlers.py` | Interface Adapters | Traduccion de errores de dominio a HTTP |

## Principios SOLID

| Principio | Ejemplo concreto |
|---|---|
| S - Responsabilidad unica | Cada caso de uso gestiona una operacion concreta |
| O - Abierto/cerrado | Los casos de uso pueden usar otra implementacion del repositorio sin modificarse |
| L - Sustitucion de Liskov | Las implementaciones cumplen el contrato definido por las clases abstractas |
| I - Segregacion de interfaces | Los puertos como `PasswordHasher`, `TokenService`, `EmailSender` e `ImageStorage` son pequenos |
| D - Inversion de dependencias | Application depende de interfaces del dominio; las implementaciones se inyectan en `dependencies.py` |

## Contrato HTTP

Las rutas publicas mantienen los nombres de campo y formatos definidos por
la API original. La compatibilidad se verifica en `tests/test_contract.py`.

## Verificacion

```bash
uv run pytest tests/ -q
uv run alembic check
docker compose up -d --build
docker compose exec api uv run alembic upgrade head
```
