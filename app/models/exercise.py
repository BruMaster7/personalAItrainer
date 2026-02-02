"""
Modelo de Ejercicio (Exercise).
Un ejercicio pertenece a una rutina y contiene información sobre series, repeticiones, etc.
"""
from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship

from app.database import Base


class Exercise(Base):
    """
    Modelo de Ejercicio.
    
    Attributes:
        id: Identificador único
        routine_id: ID de la rutina a la que pertenece
        name: Nombre del ejercicio (ej: "Sentadillas")
        description: Descripción detallada del ejercicio
        reps: Número de repeticiones
        sets: Número de series
        rest_seconds: Tiempo de descanso en segundos (opcional)
        order: Orden del ejercicio dentro de la rutina (para mostrar en orden)
        routine: Relación con la rutina
    """
    __tablename__ = "exercises"
    
    id = Column(Integer, primary_key=True, index=True)
    routine_id = Column(Integer, ForeignKey("routines.id", ondelete="CASCADE"), nullable=False)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    reps = Column(Integer, nullable=False)
    sets = Column(Integer, nullable=False)
    rest_seconds = Column(Integer, nullable=True)
    order = Column(Integer, nullable=False, default=0)
    
    # Relaciones
    routine = relationship("Routine", back_populates="exercises")
