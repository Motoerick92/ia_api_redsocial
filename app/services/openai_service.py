from openai import OpenAI
from sqlalchemy.orm import Session

from app.config import OPENAI_BASE_URL, OPENAI_API_KEY
from app import crud

# --- Configuración del Cliente de OpenAI ---
client = OpenAI(base_url=OPENAI_BASE_URL, api_key=OPENAI_API_KEY)

def get_ai_response(db: Session, sender_id: str, user_message: str) -> str:
    """
    Envía el mensaje del usuario (con historial) a un modelo de lenguaje y devuelve la respuesta.
    """
    
    # 1. Construir el historial de mensajes
    messages = [
        {
            "role": "system",
            "content": "Eres un asistente de ventas para una tienda online. Eres amable, servicial y tu objetivo es ayudar al usuario a encontrar productos y resolver sus dudas para facilitar una compra. Tienes acceso al historial de la conversación actual."
        }
    ]

    # 2. Obtener historial de la base de datos y añadirlo al contexto
    history = crud.get_messages_by_sender(db, sender_id=sender_id)
    # La historia viene del más nuevo al más viejo, la invertimos para el orden cronológico
    for message in reversed(history):
        messages.append({"role": "user", "content": message.message_text})
        messages.append({"role": "assistant", "content": message.ai_response_text})

    # 3. Añadir el mensaje actual del usuario
    messages.append({"role": "user", "content": user_message})

    try:
        completion = client.chat.completions.create(
            model="local-model",
            messages=messages,
            temperature=0.7,
        )
        ai_response = completion.choices[0].message.content
        print(f"Respuesta de la IA (con contexto): {ai_response}")
        return ai_response
    except Exception as e:
        print(f"Error al contactar el servicio de IA: {e}")
        return "Lo siento, estoy teniendo problemas para conectarme en este momento."
