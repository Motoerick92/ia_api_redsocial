import requests
from app.config import PAGE_ACCESS_TOKEN

def send_facebook_message(recipient_id: str, message_text: str):
    """
    Envía un mensaje de texto al usuario a través de la API de Messenger.
    """
    params = {
        "access_token": PAGE_ACCESS_TOKEN
    }
    headers = {
        "Content-Type": "application/json"
    }
    data = {
        "recipient": {
            "id": recipient_id
        },
        "message": {
            "text": message_text
        }
    }
    
    try:
        r = requests.post("https://graph.facebook.com/v18.0/me/messages", params=params, headers=headers, json=data)
        r.raise_for_status() # Lanza un error si la petición falló
        print(f"Mensaje enviado a {recipient_id} exitosamente.")
    except requests.exceptions.RequestException as e:
        print(f"Error al enviar mensaje a Facebook: {e}")
        print(f"Response: {e.response.text if e.response else 'No response'}")
