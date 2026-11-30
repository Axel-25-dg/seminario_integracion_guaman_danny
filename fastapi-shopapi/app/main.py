# app/main.py
# Punto de entrada estable para uvicorn/gunicorn: `uvicorn app.main:app`.
# La app en sí vive en la capa de presentación (Frameworks & Drivers).
from app.presentation.main import app  # noqa: F401

@app.get("/")
def root():
    return {"status": "ok", "message": "ShopAPI running"}