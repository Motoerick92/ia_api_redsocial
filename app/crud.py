from sqlalchemy.orm import Session
from . import models

def create_message(db: Session, sender_id: str, message_text: str, ai_response_text: str):
    """
    Crea y guarda un nuevo registro de mensaje en la base de datos.
    """
    db_message = models.Message(
        sender_id=sender_id, 
        message_text=message_text, 
        ai_response_text=ai_response_text
    )
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message

def get_messages_by_sender(db: Session, sender_id: str, limit: int = 5):
    """
    Recupera los últimos 'limit' mensajes de un sender_id específico.
    """
    return db.query(models.Message).filter(models.Message.sender_id == sender_id).order_by(models.Message.timestamp.desc()).limit(limit).all()
