"""
Configuración de la base de datos con SQLAlchemy.
Proporciona el engine, SessionLocal y Base para todos los modelos.
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from app.config import settings

# Crear el engine de SQLAlchemy
# pool_pre_ping=True verifica la conexión antes de usarla (útil para conexiones que pueden caer)
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=False  # Cambiar a True para debug de SQL queries
)

# SessionLocal es una clase factory para crear sesiones de base de datos
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base es la clase base para todos los modelos SQLAlchemy
Base = declarative_base()


def get_db():
    """
    Dependency para FastAPI que proporciona una sesión de base de datos.
    
    Yields:
        Session: Sesión de base de datos SQLAlchemy
        
    La sesión se cierra automáticamente al finalizar el request.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
