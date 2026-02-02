"""
Modelo de Rutina (Routine).
Una rutina pertenece a un entrenador y puede tener múltiples ejercicios.
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base
from app.models.student import student_routine


class Routine(Base):
    """
    Modelo de Rutina de ejercicios.
    
    Attributes:
        id: Identificador único
        trainer_id: ID del entrenador que creó la rutina
        name: Nombre de la rutina (ej: "Día A - Piernas")
        description: Descripción breve de la rutina
        created_at: Fecha de creación
        trainer: Relación con el entrenador
        exercises: Relación con los ejercicios de la rutina
        students: Relación many-to-many con alumnos que tienen asignada esta rutina
    """
    __tablename__ = "routines"
    
    id = Column(Integer, primary_key=True, index=True)
    trainer_id = Column(Integer, ForeignKey("trainers.id", ondelete="CASCADE"), nullable=False)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relaciones
    trainer = relationship("Trainer", back_populates="routines")
    exercises = relationship("Exercise", back_populates="routine", cascade="all, delete-orphan", order_by="Exercise.order")
    students = relationship("Student", secondary=student_routine, back_populates="routines")
