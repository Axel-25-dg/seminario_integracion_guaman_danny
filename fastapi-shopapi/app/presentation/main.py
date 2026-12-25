# app/presentation/main.py
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.infrastructure.config import settings
from app.infrastructure.db.database import create_tables
from app.presentation.api.error_handlers import register_exception_handlers
from app.presentation.api.routers import (
    auth,
    categories,
    debug,
    emails,
    health,
    orders,
    products,
    users,
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    yield

app = FastAPI(
    title="ShopAPI - Danny Guaman Pillajo",
    description=(
        "Reconstrucción contrato-compatible de ShopAPI, originalmente "
        "construida con Django + DRF. Consumida por apps React Native, "
        "Flutter y Kotlin sin modificaciones del lado del cliente. "
        "Implementada con Clean Architecture (Uncle Bob): domain → "
        "application → infrastructure/presentation, con la regla de "
        "dependencia apuntando siempre hacia adentro. Proyecto desarrollado "
        "por Danny Guaman Pillajo."
    ),
    version="1.0.0",
    contact={
        "name": "Danny Guaman Pillajo",
        "email": "soporte@shopapi.dev",
    },
    openapi_tags=[
        {"name": "health", "description": "Comprobación de estado del servicio."},
        {"name": "debug", "description": "Herramientas de diagnóstico para desarrollo."},
        {"name": "auth", "description": "Registro, autenticación y recuperación de contraseña."},
        {"name": "categories", "description": "Administración y consulta de categorías."},
        {"name": "products", "description": "Catálogo, inventario y subida de imágenes."},
        {"name": "orders", "description": "Creación y administración de pedidos."},
        {"name": "users", "description": "Perfil y administración de usuarios."},
        {"name": "emails", "description": "Notificaciones por correo electrónico."},
    ],
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_exception_handlers(app)


@app.get("/", tags=["health"])
def root() -> dict:
    return {
        "student_name": "Danny Guaman Pillajo",
        "project_name": "ShopAPI",
        "version": "1.0.0",
    }

app.include_router(health.router, prefix="/api")
app.include_router(debug.router, prefix="/api")
app.include_router(auth.router, prefix="/api")
app.include_router(categories.router, prefix="/api")
app.include_router(products.router, prefix="/api")
app.include_router(orders.router, prefix="/api")
app.include_router(users.router, prefix="/api")
app.include_router(emails.router, prefix="/api")

settings.MEDIA_ROOT.mkdir(parents=True, exist_ok=True)
app.mount(settings.MEDIA_URL, StaticFiles(directory=settings.MEDIA_ROOT), name="media")