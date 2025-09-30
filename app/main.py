from fastapi import FastAPI
from app.routers import webhook
from . import models
from .database import engine

# Crear las tablas de la base de datos (SQLAlchemy se encarga de no recrearlas si ya existen)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Social Media AI API")

# Incluir las rutas del webhook
app.include_router(webhook.router)

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "API is running. Visit /docs for documentation."}
