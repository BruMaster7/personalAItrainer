"""
Router de autenticación: registro y login de entrenadores.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.trainer import TrainerCreate, TrainerLogin, Token, TrainerResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=TrainerResponse, status_code=status.HTTP_201_CREATED)
def register(trainer_data: TrainerCreate, db: Session = Depends(get_db)):
    """
    Registra un nuevo entrenador.
    
    Args:
        trainer_data: Datos del entrenador (email y password)
        db: Sesión de base de datos
        
    Returns:
        TrainerResponse: Datos del entrenador creado
        
    Raises:
        HTTPException: Si el email ya está registrado
    """
    try:
        trainer = AuthService.register_trainer(db, trainer_data)
        return trainer
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.post("/login", response_model=Token)
def login(credentials: TrainerLogin, db: Session = Depends(get_db)):
    """
    Login de entrenador y generación de token JWT.
    
    Args:
        credentials: Email y password
        db: Sesión de base de datos
        
    Returns:
        Token: JWT token de acceso
        
    Raises:
        HTTPException: Si las credenciales son inválidas
    """
    trainer = AuthService.authenticate_trainer(db, credentials.email, credentials.password)
    
    if not trainer:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email o contraseña incorrectos"
        )
    
    token = AuthService.create_trainer_token(trainer)
    return token
