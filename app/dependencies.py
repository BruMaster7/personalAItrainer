"""
Dependencias comunes de FastAPI para inyección de dependencias.
Incluye autenticación JWT y sesión de base de datos.
"""
from typing import Generator, Optional

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.trainer import Trainer
from app.utils.security import decode_access_token

# Esquema de seguridad HTTP Bearer para JWT
security = HTTPBearer()


def get_current_trainer(
    credentials: HTTPAuthCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> Trainer:
    """
    Dependency que extrae y valida el token JWT del header Authorization.
    
    Args:
        credentials: Credenciales HTTP Bearer (token JWT)
        db: Sesión de base de datos
        
    Returns:
        Trainer: Entrenador autenticado
        
    Raises:
        HTTPException: Si el token es inválido o el usuario no existe
    """
    token = credentials.credentials
    
    # Decodificar el token para obtener el email
    email = decode_access_token(token)
    
    if email is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Buscar el entrenador en la base de datos
    trainer = db.query(Trainer).filter(Trainer.email == email).first()
    
    if trainer is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario no encontrado",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return trainer
