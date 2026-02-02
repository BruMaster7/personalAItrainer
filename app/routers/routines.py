"""
Router de rutinas: CRUD de rutinas con multi-tenancy, asignación a alumnos, y gestión de ejercicios.
"""
from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.trainer import Trainer
from app.models.routine import Routine
from app.models.student import Student
from app.models.exercise import Exercise
from app.schemas.routine import RoutineCreate, RoutineUpdate, RoutineResponse, RoutineAssign
from app.schemas.exercise import ExerciseCreate, ExerciseResponse
from app.dependencies import get_current_trainer

router = APIRouter(prefix="/routines", tags=["Routines"])


@router.post("", response_model=RoutineResponse, status_code=status.HTTP_201_CREATED)
def create_routine(
    routine_data: RoutineCreate,
    db: Session = Depends(get_db),
    current_trainer: Trainer = Depends(get_current_trainer)
):
    """
    Crea una nueva rutina para el entrenador actual.
    
    Args:
        routine_data: Datos de la rutina a crear
        db: Sesión de base de datos
        current_trainer: Entrenador autenticado
        
    Returns:
        RoutineResponse: Rutina creada
    """
    routine = Routine(
        **routine_data.model_dump(),
        trainer_id=current_trainer.id
    )
    
    db.add(routine)
    db.commit()
    db.refresh(routine)
    
    return routine


@router.get("", response_model=List[RoutineResponse])
def list_routines(
    db: Session = Depends(get_db),
    current_trainer: Trainer = Depends(get_current_trainer)
):
    """
    Lista todas las rutinas del entrenador actual.
    
    Args:
        db: Sesión de base de datos
        current_trainer: Entrenador autenticado
        
    Returns:
        List[RoutineResponse]: Lista de rutinas con ejercicios
    """
    routines = db.query(Routine).filter(Routine.trainer_id == current_trainer.id).all()
    return routines


@router.get("/{routine_id}", response_model=RoutineResponse)
def get_routine(
    routine_id: int,
    db: Session = Depends(get_db),
    current_trainer: Trainer = Depends(get_current_trainer)
):
    """
    Obtiene una rutina específica con sus ejercicios.
    
    Args:
        routine_id: ID de la rutina
        db: Sesión de base de datos
        current_trainer: Entrenador autenticado
        
    Returns:
        RoutineResponse: Datos de la rutina con ejercicios
        
    Raises:
        HTTPException: Si la rutina no existe o no pertenece al entrenador
    """
    routine = db.query(Routine).filter(
        Routine.id == routine_id,
        Routine.trainer_id == current_trainer.id
    ).first()
    
    if not routine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rutina no encontrada"
        )
    
    return routine


@router.put("/{routine_id}", response_model=RoutineResponse)
def update_routine(
    routine_id: int,
    routine_data: RoutineUpdate,
    db: Session = Depends(get_db),
    current_trainer: Trainer = Depends(get_current_trainer)
):
    """
    Actualiza una rutina.
    
    Args:
        routine_id: ID de la rutina
        routine_data: Datos a actualizar
        db: Sesión de base de datos
        current_trainer: Entrenador autenticado
        
    Returns:
        RoutineResponse: Rutina actualizada
        
    Raises:
        HTTPException: Si la rutina no existe o no pertenece al entrenador
    """
    routine = db.query(Routine).filter(
        Routine.id == routine_id,
        Routine.trainer_id == current_trainer.id
    ).first()
    
    if not routine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rutina no encontrada"
        )
    
    update_data = routine_data.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(routine, field, value)
    
    db.commit()
    db.refresh(routine)
    
    return routine


@router.delete("/{routine_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_routine(
    routine_id: int,
    db: Session = Depends(get_db),
    current_trainer: Trainer = Depends(get_current_trainer)
):
    """
    Elimina una rutina.
    
    Args:
        routine_id: ID de la rutina
        db: Sesión de base de datos
        current_trainer: Entrenador autenticado
        
    Raises:
        HTTPException: Si la rutina no existe o no pertenece al entrenador
    """
    routine = db.query(Routine).filter(
        Routine.id == routine_id,
        Routine.trainer_id == current_trainer.id
    ).first()
    
    if not routine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rutina no encontrada"
        )
    
    db.delete(routine)
    db.commit()


@router.post("/{routine_id}/assign", status_code=status.HTTP_200_OK)
def assign_routine_to_student(
    routine_id: int,
    assignment: RoutineAssign,
    db: Session = Depends(get_db),
    current_trainer: Trainer = Depends(get_current_trainer)
):
    """
    Asigna una rutina a un alumno.
    
    Args:
        routine_id: ID de la rutina
        assignment: Datos de asignación (student_id)
        db: Sesión de base de datos
        current_trainer: Entrenador autenticado
        
    Returns:
        dict: Mensaje de confirmación
        
    Raises:
        HTTPException: Si la rutina o alumno no existen, no pertenecen al entrenador,
                      o la rutina ya está asignada al alumno
    """
    # Verificar que la rutina existe y pertenece al entrenador
    routine = db.query(Routine).filter(
        Routine.id == routine_id,
        Routine.trainer_id == current_trainer.id
    ).first()
    
    if not routine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rutina no encontrada"
        )
    
    # Verificar que el alumno existe y pertenece al entrenador
    student = db.query(Student).filter(
        Student.id == assignment.student_id,
        Student.trainer_id == current_trainer.id
    ).first()
    
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alumno no encontrado"
        )
    
    # Verificar si ya está asignada
    if routine in student.routines:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La rutina ya está asignada a este alumno"
        )
    
    # Asignar la rutina al alumno
    student.routines.append(routine)
    db.commit()
    
    return {"message": f"Rutina '{routine.name}' asignada a {student.name}"}


@router.post("/{routine_id}/exercises", response_model=ExerciseResponse, status_code=status.HTTP_201_CREATED)
def add_exercise_to_routine(
    routine_id: int,
    exercise_data: ExerciseCreate,
    db: Session = Depends(get_db),
    current_trainer: Trainer = Depends(get_current_trainer)
):
    """
    Añade un ejercicio a una rutina.
    
    Args:
        routine_id: ID de la rutina
        exercise_data: Datos del ejercicio a crear
        db: Sesión de base de datos
        current_trainer: Entrenador autenticado
        
    Returns:
        ExerciseResponse: Ejercicio creado
        
    Raises:
        HTTPException: Si la rutina no existe o no pertenece al entrenador
    """
    # Verificar que la rutina existe y pertenece al entrenador
    routine = db.query(Routine).filter(
        Routine.id == routine_id,
        Routine.trainer_id == current_trainer.id
    ).first()
    
    if not routine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rutina no encontrada"
        )
    
    exercise = Exercise(
        **exercise_data.model_dump(),
        routine_id=routine_id
    )
    
    db.add(exercise)
    db.commit()
    db.refresh(exercise)
    
    return exercise
