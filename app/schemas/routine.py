"""
Schemas de Pydantic para validación de datos de Rutinas.
"""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, ConfigDict

from app.schemas.exercise import ExerciseResponse


class RoutineBase(BaseModel):
    """Base schema con campos comunes."""
    name: str
    description: Optional[str] = None


class RoutineCreate(RoutineBase):
    """Schema para crear una nueva rutina."""
    pass


class RoutineUpdate(BaseModel):
    """Schema para actualizar una rutina (todos los campos opcionales)."""
    name: Optional[str] = None
    description: Optional[str] = None


class RoutineResponse(RoutineBase):
    """Schema para respuesta con datos completos de rutina, incluyendo ejercicios."""
    id: int
    trainer_id: int
    created_at: datetime
    exercises: List[ExerciseResponse] = []
    
    model_config = ConfigDict(from_attributes=True)


class RoutineAssign(BaseModel):
    """Schema para asignar una rutina a un alumno."""
    student_id: int
