"""
Schemas de Pydantic para validación de datos de Alumnos.
"""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, ConfigDict


class StudentBase(BaseModel):
    """Base schema con campos comunes."""
    name: str
    phone: Optional[str] = None
    telegram_chat_id: Optional[str] = None


class StudentCreate(StudentBase):
    """Schema para crear un nuevo alumno."""
    pass


class StudentUpdate(BaseModel):
    """Schema para actualizar un alumno (todos los campos opcionales)."""
    name: Optional[str] = None
    phone: Optional[str] = None
    telegram_chat_id: Optional[str] = None


class RoutineBasic(BaseModel):
    """Schema básico de rutina (sin ejercicios) para evitar referencias circulares."""
    id: int
    name: str
    description: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)


class StudentResponse(StudentBase):
    """Schema para respuesta con datos completos de alumno."""
    id: int
    trainer_id: int
    created_at: datetime
    routines: List[RoutineBasic] = []
    
    model_config = ConfigDict(from_attributes=True)
