from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import DATABASE_URL

# URL de la base de datos por defecto (SQLite para desarrollo local)
LOCAL_SQLALCHEMY_DATABASE_URL = "sqlite:///./social_api.db"

if DATABASE_URL:
    # Estamos en producción (Render), usamos PostgreSQL
    engine = create_engine(DATABASE_URL)
else:
    # Estamos en local, usamos SQLite
    engine = create_engine(
        LOCAL_SQLALCHEMY_DATABASE_URL, 
        connect_args={"check_same_thread": False} # Necesario solo para SQLite
    )

# Creador de sesiones de la base de datos
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Clase base para nuestros modelos ORM (los usaremos en models.py)
Base = declarative_base()
