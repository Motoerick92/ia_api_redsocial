from fastapi import APIRouter, Request, HTTPException, Response, Depends
from sqlalchemy.orm import Session

from app.config import VERIFY_TOKEN
from app.services.openai_service import get_ai_response
from app.services.facebook_service import send_facebook_message
from app.dependencies import get_db
from app import crud

router = APIRouter()

@router.get("/webhook/social")
def verify_webhook(request: Request):
    """
    Verificación del Webhook de Facebook.
    """
    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        print("WEBHOOK_VERIFIED")
        return Response(content=challenge, media_type="text/plain")
    
    raise HTTPException(status_code=403, detail="Verification token mismatch")

@router.post("/webhook/social")
async def receive_webhook(request: Request, db: Session = Depends(get_db)):
    """
    Recibe los mensajes de los usuarios desde Messenger y los guarda en la BD.
    """
    payload = await request.json()
    print("Payload recibido:", payload)

    if payload.get("object") == "page":
        for entry in payload.get("entry", []):
            for message_event in entry.get("messaging", []):
                if "message" in message_event:
                    sender_id = message_event["sender"]["id"]
                    message_text = message_event["message"].get("text")

                    if message_text:
                        print(f"Mensaje de {sender_id}: {message_text}")
                        # 1. Obtener respuesta de la IA (ahora con contexto)
                        ai_response = get_ai_response(
                            db=db, 
                            sender_id=sender_id, 
                            user_message=message_text
                        )
                        
                        # 2. Enviar respuesta al usuario
                        send_facebook_message(sender_id, ai_response)

                        # 3. Guardar la conversación en la base de datos
                        crud.create_message(
                            db=db, 
                            sender_id=sender_id, 
                            message_text=message_text, 
                            ai_response_text=ai_response
                        )
                        print(f"Conversación con {sender_id} guardada en la BD.")

        return Response(content="EVENT_RECEIVED", status_code=200)

    raise HTTPException(status_code=404, detail="Event not supported")
