"""
Servicio de IA para explicaciones de ejercicios usando Claude (Anthropic).
Este servicio está aislado y puede ser fácilmente reemplazado por otro LLM.
"""
from typing import Optional
import anthropic

from app.config import settings


class AIService:
    """
    Servicio de IA para generar explicaciones y responder dudas sobre ejercicios.
    
    Utiliza Claude de Anthropic. Puede ser extendido para soportar otros modelos.
    """
    
    def __init__(self):
        """Inicializa el cliente de Anthropic."""
        self.client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)
        self.model = "claude-3-5-sonnet-20241022"  # Modelo recomendado
    
    def explain_exercise(self, exercise_name: str, exercise_description: Optional[str] = None) -> str:
        """
        Genera una explicación detallada de un ejercicio.
        
        Args:
            exercise_name: Nombre del ejercicio
            exercise_description: Descripción adicional del ejercicio (opcional)
            
        Returns:
            str: Explicación generada por la IA
        """
        prompt = f"""Eres un entrenador físico experto. Explica de forma clara y concisa el siguiente ejercicio:

Ejercicio: {exercise_name}
"""
        
        if exercise_description:
            prompt += f"Descripción: {exercise_description}\n"
        
        prompt += """
Incluye:
1. Técnica correcta de ejecución
2. Músculos principales trabajados
3. Errores comunes a evitar
4. Consejos para principiantes

Responde en español y de forma amigable."""
        
        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=1024,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            return message.content[0].text
        except Exception as e:
            return f"No pude generar una explicación en este momento. Error: {str(e)}"
    
    def answer_question(self, question: str, context: Optional[str] = None) -> str:
        """
        Responde una pregunta del alumno sobre entrenamiento.
        
        Args:
            question: Pregunta del alumno
            context: Contexto adicional (ej: rutina actual, ejercicio específico)
            
        Returns:
            str: Respuesta generada por la IA
        """
        prompt = f"""Eres un entrenador físico experto y amigable. Responde la siguiente pregunta:

Pregunta: {question}
"""
        
        if context:
            prompt += f"\nContexto: {context}\n"
        
        prompt += "\nResponde en español de forma clara, concisa y motivadora."
        
        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=1024,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            return message.content[0].text
        except Exception as e:
            return f"No pude responder tu pregunta en este momento. Por favor, intenta más tarde."


# Instancia global del servicio de IA (singleton)
ai_service = AIService()
