"""
Router de alumnos: CRUD de alumnos con multi-tenancy (cada entrenador ve solo sus alumnos).
"""
from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.trainer import Trainer
from app.models.student import Student
from app.schemas.student import StudentCreate, StudentUpdate, StudentResponse
from app.dependencies import get_current_trainer

router = APIRouter(prefix="/students", tags=["Students"])


@router.post("", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(
    student_data: StudentCreate,
    db: Session = Depends(get_db),
    current_trainer: Trainer = Depends(get_current_trainer)
):
    """
    Crea un nuevo alumno para el entrenador actual.
    
    Args:
        student_data: Datos del alumno a crear
        db: Sesión de base de datos
        current_trainer: Entrenador autenticado
        
    Returns:
        StudentResponse: Alumno creado
        
    Raises:
        HTTPException: Si el telegram_chat_id ya está en uso
    """
    # Verificar si el telegram_chat_id ya existe (si se proporciona)
    if student_data.telegram_chat_id:
        existing = db.query(Student).filter(
            Student.telegram_chat_id == student_data.telegram_chat_id
        ).first()
        
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Este chat ID de Telegram ya está registrado"
            )
    
    student = Student(
        **student_data.model_dump(),
        trainer_id=current_trainer.id
    )
    
    db.add(student)
    db.commit()
    db.refresh(student)
    
    return student


@router.get("", response_model=List[StudentResponse])
def list_students(
    db: Session = Depends(get_db),
    current_trainer: Trainer = Depends(get_current_trainer)
):
    """
    Lista todos los alumnos del entrenador actual.
    
    Args:
        db: Sesión de base de datos
        current_trainer: Entrenador autenticado
        
    Returns:
        List[StudentResponse]: Lista de alumnos
    """
    students = db.query(Student).filter(Student.trainer_id == current_trainer.id).all()
    return students


@router.get("/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_trainer: Trainer = Depends(get_current_trainer)
):
    """
    Obtiene un alumno específico (solo si pertenece al entrenador actual).
    
    Args:
        student_id: ID del alumno
        db: Sesión de base de datos
        current_trainer: Entrenador autenticado
        
    Returns:
        StudentResponse: Datos del alumno
        
    Raises:
        HTTPException: Si el alumno no existe o no pertenece al entrenador
    """
    student = db.query(Student).filter(
        Student.id == student_id,
        Student.trainer_id == current_trainer.id
    ).first()
    
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alumno no encontrado"
        )
    
    return student


@router.put("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student_data: StudentUpdate,
    db: Session = Depends(get_db),
    current_trainer: Trainer = Depends(get_current_trainer)
):
    """
    Actualiza un alumno (solo si pertenece al entrenador actual).
    
    Args:
        student_id: ID del alumno
        student_data: Datos a actualizar
        db: Sesión de base de datos
        current_trainer: Entrenador autenticado
        
    Returns:
        StudentResponse: Alumno actualizado
        
    Raises:
        HTTPException: Si el alumno no existe o no pertenece al entrenador
    """
    student = db.query(Student).filter(
        Student.id == student_id,
        Student.trainer_id == current_trainer.id
    ).first()
    
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alumno no encontrado"
        )
    
    # Actualizar solo los campos proporcionados
    update_data = student_data.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(student, field, value)
    
    db.commit()
    db.refresh(student)
    
    return student


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_trainer: Trainer = Depends(get_current_trainer)
):
    """
    Elimina un alumno (solo si pertenece al entrenador actual).
    
    Args:
        student_id: ID del alumno
        db: Sesión de base de datos
        current_trainer: Entrenador autenticado
        
    Raises:
        HTTPException: Si el alumno no existe o no pertenece al entrenador
    """
    student = db.query(Student).filter(
        Student.id == student_id,
        Student.trainer_id == current_trainer.id
    ).first()
    
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alumno no encontrado"
        )
    
    db.delete(student)
    db.commit()
