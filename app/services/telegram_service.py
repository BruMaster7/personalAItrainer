"""
Servicio de Telegram para manejo de mensajes y comandos del bot.
Maneja la lógica de interacción con alumnos vía Telegram.
"""
import httpx
from typing import Optional, List
from sqlalchemy.orm import Session

from app.config import settings
from app.models.student import Student
from app.models.routine import Routine
from app.models.exercise import Exercise
from app.services.ai_service import ai_service


class TelegramService:
    """
    Servicio para interactuar con la API de Telegram.
    
    Maneja el envío de mensajes y la lógica de comandos del bot.
    """
    
    def __init__(self):
        """Inicializa el servicio con la URL base de la API de Telegram."""
        self.base_url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}"
    
    async def send_message(self, chat_id: str, text: str) -> dict:
        """
        Envía un mensaje de texto a un chat de Telegram.
        
        Args:
            chat_id: ID del chat de destino
            text: Texto del mensaje
            
        Returns:
            dict: Respuesta de la API de Telegram
        """
        url = f"{self.base_url}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": text,
            "parse_mode": "Markdown"
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.post(url, json=payload)
            return response.json()
    
    async def handle_start_command(self, chat_id: str, student: Optional[Student]) -> str:
        """
        Maneja el comando /start.
        
        Args:
            chat_id: ID del chat
            student: Alumno asociado (si existe)
            
        Returns:
            str: Mensaje de bienvenida
        """
        if student:
            return f"""¡Hola {student.name}! 👋

Bienvenido a PersonalTrAIner. Soy tu asistente virtual de entrenamiento.

Comandos disponibles:
/rutinas - Ver tus rutinas asignadas
/rutina [nombre] - Ver ejercicios de una rutina específica

También puedes hacerme preguntas sobre ejercicios y entrenamiento."""
        else:
            return """¡Hola! 👋

Tu entrenador aún no te ha dado de alta en el sistema.
Por favor, contacta con tu entrenador para que te registre."""
    
    async def handle_routines_command(self, student: Student) -> str:
        """
        Maneja el comando /rutinas.
        
        Args:
            student: Alumno que solicita sus rutinas
            
        Returns:
            str: Lista de rutinas asignadas
        """
        if not student.routines:
            return "Aún no tienes rutinas asignadas. Contacta con tu entrenador."
        
        message = f"📋 *Tus rutinas ({len(student.routines)}):*\n\n"
        
        for routine in student.routines:
            message += f"• *{routine.name}*\n"
            if routine.description:
                message += f"  _{routine.description}_\n"
            message += f"  ({len(routine.exercises)} ejercicios)\n\n"
        
        message += "\nUsa `/rutina [nombre]` para ver los ejercicios de una rutina."
        
        return message
    
    async def handle_routine_command(self, student: Student, routine_name: str) -> str:
        """
        Maneja el comando /rutina [nombre].
        
        Args:
            student: Alumno que solicita la rutina
            routine_name: Nombre de la rutina solicitada
            
        Returns:
            str: Detalles de la rutina con ejercicios
        """
        # Buscar la rutina por nombre (case insensitive)
        routine = None
        for r in student.routines:
            if r.name.lower() == routine_name.lower():
                routine = r
                break
        
        if not routine:
            available = ", ".join([r.name for r in student.routines])
            return f"No encontré la rutina '{routine_name}'.\n\nTus rutinas disponibles: {available}"
        
        message = f"💪 *{routine.name}*\n"
        if routine.description:
            message += f"_{routine.description}_\n"
        message += "\n"
        
        if not routine.exercises:
            message += "Esta rutina aún no tiene ejercicios."
            return message
        
        for idx, exercise in enumerate(routine.exercises, 1):
            message += f"*{idx}. {exercise.name}*\n"
            message += f"   Series: {exercise.sets} x {exercise.reps} repeticiones\n"
            
            if exercise.rest_seconds:
                rest_min = exercise.rest_seconds // 60
                rest_sec = exercise.rest_seconds % 60
                if rest_min > 0:
                    message += f"   Descanso: {rest_min}min {rest_sec}seg\n"
                else:
                    message += f"   Descanso: {rest_sec}seg\n"
            
            if exercise.description:
                message += f"   ℹ️ {exercise.description}\n"
            
            message += "\n"
        
        message += "\n💡 Tip: Puedes pedirme que te explique cualquier ejercicio!"
        
        return message
    
    async def handle_text_message(self, student: Student, text: str) -> str:
        """
        Maneja mensajes de texto libre (preguntas del alumno).
        
        Args:
            student: Alumno que envía el mensaje
            text: Texto del mensaje
            
        Returns:
            str: Respuesta generada por la IA
        """
        # Preparar contexto con las rutinas del alumno
        context = f"Alumno: {student.name}\n"
        
        if student.routines:
            context += f"Rutinas asignadas: {', '.join([r.name for r in student.routines])}"
        
        # Usar el servicio de IA para responder
        response = ai_service.answer_question(text, context)
        
        return response
    
    async def process_update(self, db: Session, update_data: dict):
        """
        Procesa un update completo de Telegram.
        
        Args:
            db: Sesión de base de datos
            update_data: Datos del update de Telegram
        """
        # Extraer información del mensaje
        message = update_data.get("message")
        if not message:
            return
        
        chat_id = str(message["chat"]["id"])
        text = message.get("text", "")
        
        # Buscar al alumno por chat_id
        student = db.query(Student).filter(Student.telegram_chat_id == chat_id).first()
        
        # Determinar qué comando o mensaje procesar
        if text.startswith("/start"):
            response_text = await self.handle_start_command(chat_id, student)
        
        elif text.startswith("/rutinas"):
            if not student:
                response_text = "No estás registrado. Contacta con tu entrenador."
            else:
                response_text = await self.handle_routines_command(student)
        
        elif text.startswith("/rutina "):
            if not student:
                response_text = "No estás registrado. Contacta con tu entrenador."
            else:
                routine_name = text[8:].strip()  # Remover "/rutina "
                response_text = await self.handle_routine_command(student, routine_name)
        
        else:
            # Mensaje de texto libre
            if not student:
                response_text = "No estás registrado. Contacta con tu entrenador para usar este servicio."
            else:
                response_text = await self.handle_text_message(student, text)
        
        # Enviar la respuesta
        await self.send_message(chat_id, response_text)


# Instancia global del servicio de Telegram
telegram_service = TelegramService()
