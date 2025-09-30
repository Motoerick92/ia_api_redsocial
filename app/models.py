from sqlalchemy import Column, Integer, String, DateTime, func
from .database import Base

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    sender_id = Column(String, index=True, nullable=False)
    message_text = Column(String, nullable=False)
    ai_response_text = Column(String, nullable=True)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
