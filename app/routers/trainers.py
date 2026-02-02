"""
Router de entrenadores: obtener información del entrenador actual.
"""
from fastapi import APIRouter, Depends

from app.models.trainer import Trainer
from app.schemas.trainer import TrainerResponse
from app.dependencies import get_current_trainer

router = APIRouter(prefix="/trainers", tags=["Trainers"])


@router.get("/me", response_model=TrainerResponse)
def get_current_trainer_info(current_trainer: Trainer = Depends(get_current_trainer)):
    """
    Obtiene información del entrenador autenticado.
    
    Args:
        current_trainer: Entrenador autenticado (inyectado por dependency)
        
    Returns:
        TrainerResponse: Datos del entrenador
    """
    return current_trainer
