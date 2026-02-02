"""
Schemas de Pydantic para validación de datos de Ejercicios.
"""
from typing import Optional
from pydantic import BaseModel, ConfigDict


class ExerciseBase(BaseModel):
    """Base schema con campos comunes."""
    name: str
    description: Optional[str] = None
    reps: int
    sets: int
    rest_seconds: Optional[int] = None
    order: int = 0


class ExerciseCreate(ExerciseBase):
    """Schema para crear un nuevo ejercicio."""
    pass


class ExerciseUpdate(BaseModel):
    """Schema para actualizar un ejercicio (todos los campos opcionales)."""
    name: Optional[str] = None
    description: Optional[str] = None
    reps: Optional[int] = None
    sets: Optional[int] = None
    rest_seconds: Optional[int] = None
    order: Optional[int] = None


class ExerciseResponse(ExerciseBase):
    """Schema para respuesta con datos completos de ejercicio."""
    id: int
    routine_id: int
    
    model_config = ConfigDict(from_attributes=True)
