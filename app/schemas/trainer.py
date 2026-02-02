"""
Schemas de Pydantic para validación de datos de Entrenadores.
"""
from datetime import datetime
from pydantic import BaseModel, EmailStr, ConfigDict


class TrainerCreate(BaseModel):
    """Schema para crear un nuevo entrenador."""
    email: EmailStr
    password: str


class TrainerLogin(BaseModel):
    """Schema para login de entrenador."""
    email: EmailStr
    password: str


class TrainerResponse(BaseModel):
    """Schema para respuesta con datos de entrenador."""
    id: int
    email: str
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class Token(BaseModel):
    """Schema para respuesta de token JWT."""
    access_token: str
    token_type: str = "bearer"
