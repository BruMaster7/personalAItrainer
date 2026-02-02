"""
Schemas para mensajes de Telegram.
"""
from typing import Optional, Dict, Any
from pydantic import BaseModel


class TelegramUpdate(BaseModel):
    """
    Schema simplificado para updates de Telegram.
    Telegram envía muchos campos, aquí capturamos los esenciales.
    """
    update_id: int
    message: Optional[Dict[str, Any]] = None
    
    
class TelegramMessage(BaseModel):
    """Schema para un mensaje de Telegram."""
    message_id: int
    chat: Dict[str, Any]
    text: Optional[str] = None
    from_user: Optional[Dict[str, Any]] = None
