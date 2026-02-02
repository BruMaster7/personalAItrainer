"""
Router de Telegram: webhook para recibir mensajes del bot.
"""
from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.telegram_service import telegram_service

router = APIRouter(prefix="/telegram", tags=["Telegram"])


@router.post("/webhook")
async def telegram_webhook(request: Request, db: Session = Depends(get_db)):
    """
    Webhook que recibe updates de Telegram.
    
    Este endpoint es llamado por Telegram cada vez que hay un nuevo mensaje.
    No requiere autenticación (Telegram verifica con el bot token).
    
    Args:
        request: Request de FastAPI
        db: Sesión de base de datos
        
    Returns:
        dict: Respuesta de confirmación
    """
    # Obtener el JSON del update
    update_data = await request.json()
    
    # Procesar el update con el servicio de Telegram
    await telegram_service.process_update(db, update_data)
    
    return {"ok": True}
