from .database import SessionLocal

def get_db():
    """
    Dependencia de FastAPI para obtener una sesión de base de datos.
    Asegura que la sesión se cierre siempre después de la petición.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
