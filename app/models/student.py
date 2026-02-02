"""
Modelo de Alumno (Student).
Un alumno pertenece a un entrenador y puede tener múltiples rutinas asignadas.
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


# Tabla de asociaciónMany-to-Many entre Student y Routine
student_routine = Table(
    'student_routine',
    Base.metadata,
    Column('id', Integer, primary_key=True),
    Column('student_id', Integer, ForeignKey('students.id', ondelete='CASCADE')),
    Column('routine_id', Integer, ForeignKey('routines.id', ondelete='CASCADE')),
    Column('assigned_at', DateTime(timezone=True), server_default=func.now())
)


class Student(Base):
    """
    Modelo de Alumno.
    
    Attributes:
        id: Identificador único
        trainer_id: ID del entrenador al que pertenece
        name: Nombre del alumno
        phone: Teléfono de contacto
        telegram_chat_id: Chat ID de Telegram (único globalmente)
        created_at: Fecha de creación
        trainer: Relación con el entrenador
        routines: Relación many-to-many con rutinas asignadas
    """
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True)
    trainer_id = Column(Integer, ForeignKey("trainers.id", ondelete="CASCADE"), nullable=False)
    name = Column(String, nullable=False)
    phone = Column(String, nullable=True)
    telegram_chat_id = Column(String, unique=True, index=True, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relaciones
    trainer = relationship("Trainer", back_populates="students")
    routines = relationship("Routine", secondary=student_routine, back_populates="students")
