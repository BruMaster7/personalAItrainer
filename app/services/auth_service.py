"""
Servicio de autenticación para entrenadores.
Maneja registro, login y validación de tokens.
"""
from datetime import timedelta
from typing import Optional

from sqlalchemy.orm import Session

from app.models.trainer import Trainer
from app.schemas.trainer import TrainerCreate, Token
from app.utils.security import hash_password, verify_password, create_access_token
from app.config import settings


class AuthService:
    """
    Servicio de autenticación.
    
    Proporciona métodos para registro, login y generación de tokens JWT.
    """
    
    @staticmethod
    def register_trainer(db: Session, trainer_data: TrainerCreate) -> Trainer:
        """
        Registra un nuevo entrenador.
        
        Args:
            db: Sesión de base de datos
            trainer_data: Datos del entrenador a crear
            
        Returns:
            Trainer: Entrenador creado
            
        Raises:
            ValueError: Si el email ya está registrado
        """
        # Verificar si el email ya existe
        existing = db.query(Trainer).filter(Trainer.email == trainer_data.email).first()
        if existing:
            raise ValueError("El email ya está registrado")
        
        # Crear el entrenador con password hasheado
        hashed_pwd = hash_password(trainer_data.password)
        trainer = Trainer(
            email=trainer_data.email,
            hashed_password=hashed_pwd
        )
        
        db.add(trainer)
        db.commit()
        db.refresh(trainer)
        
        return trainer
    
    @staticmethod
    def authenticate_trainer(db: Session, email: str, password: str) -> Optional[Trainer]:
        """
        Autentica un entrenador por email y password.
        
        Args:
            db: Sesión de base de datos
            email: Email del entrenador
            password: Contraseña en texto plano
            
        Returns:
            Optional[Trainer]: Entrenador si las credenciales son válidas, None si no
        """
        trainer = db.query(Trainer).filter(Trainer.email == email).first()
        
        if not trainer:
            return None
        
        if not verify_password(password, trainer.hashed_password):
            return None
        
        return trainer
    
    @staticmethod
    def create_trainer_token(trainer: Trainer) -> Token:
        """
        Crea un JWT token para un entrenador.
        
        Args:
            trainer: Entrenador para el cual crear el token
            
        Returns:
            Token: Objeto con access_token y token_type
        """
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": trainer.email},
            expires_delta=access_token_expires
        )
        
        return Token(access_token=access_token, token_type="bearer")
