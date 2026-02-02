"""
Router de ejercicios: actualización y eliminación de ejercicios.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.trainer import Trainer
from app.models.exercise import Exercise
from app.schemas.exercise import ExerciseUpdate, ExerciseResponse
from app.dependencies import get_current_trainer

router = APIRouter(prefix="/exercises", tags=["Exercises"])


@router.put("/{exercise_id}", response_model=ExerciseResponse)
def update_exercise(
    exercise_id: int,
    exercise_data: ExerciseUpdate,
    db: Session = Depends(get_db),
    current_trainer: Trainer = Depends(get_current_trainer)
):
    """
    Actualiza un ejercicio.
    
    Solo se puede actualizar si la rutina del ejercicio pertenece al entrenador actual.
    
    Args:
        exercise_id: ID del ejercicio
        exercise_data: Datos a actualizar
        db: Sesión de base de datos
        current_trainer: Entrenador autenticado
        
    Returns:
        ExerciseResponse: Ejercicio actualizado
        
    Raises:
        HTTPException: Si el ejercicio no existe o no pertenece al entrenador
    """
    exercise = db.query(Exercise).filter(Exercise.id == exercise_id).first()
    
    if not exercise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ejercicio no encontrado"
        )
    
    # Verificar que la rutina del ejercicio pertenece al entrenador
    if exercise.routine.trainer_id != current_trainer.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tienes permiso para modificar este ejercicio"
        )
    
    update_data = exercise_data.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(exercise, field, value)
    
    db.commit()
    db.refresh(exercise)
    
    return exercise


@router.delete("/{exercise_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_exercise(
    exercise_id: int,
    db: Session = Depends(get_db),
    current_trainer: Trainer = Depends(get_current_trainer)
):
    """
    Elimina un ejercicio.
    
    Solo se puede eliminar si la rutina del ejercicio pertenece al entrenador actual.
    
    Args:
        exercise_id: ID del ejercicio
        db: Sesión de base de datos
        current_trainer: Entrenador autenticado
        
    Raises:
        HTTPException: Si el ejercicio no existe o no pertenece al entrenador
    """
    exercise = db.query(Exercise).filter(Exercise.id == exercise_id).first()
    
    if not exercise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ejercicio no encontrado"
        )
    
    # Verificar que la rutina del ejercicio pertenece al entrenador
    if exercise.routine.trainer_id != current_trainer.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tienes permiso para eliminar este ejercicio"
        )
    
    db.delete(exercise)
    db.commit()
