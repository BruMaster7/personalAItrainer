"""
Modelo de Entrenador (Trainer).
Un entrenador puede tener múltiples alumnos y crear múltiples rutinas.
"""
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Trainer(Base):
    """
    Modelo de Entrenador.
    
    Attributes:
        id: Identificador único
        email: Email único del entrenador (usado para login)
        hashed_password: Contraseña hasheada con bcrypt
        created_at: Fecha de creación
        students: Relación con estudiantes (uno a muchos)
        routines: Relación con rutinas (uno a muchos)
    """
    __tablename__ = "trainers"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relaciones
    students = relationship("Student", back_populates="trainer", cascade="all, delete-orphan")
    routines = relationship("Routine", back_populates="trainer", cascade="all, delete-orphan")
