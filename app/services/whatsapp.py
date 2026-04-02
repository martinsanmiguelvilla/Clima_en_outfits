import os
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
from_number = os.getenv("TWILIO_WHATSAPP_FROM")

if not account_sid or not auth_token or not from_number:
    raise ValueError("Faltan variables de entorno de Twilio")

client = Client(account_sid, auth_token)

def send_whatsapp_message(to_number: str, body: str) -> str:
    if not to_number:
        raise ValueError("El número de destino es obligatorio")

    if not to_number.startswith("whatsapp:"):
        to_number = f"whatsapp:{to_number}"

    message = client.messages.create(
        from_=from_number,
        to=to_number,
        body=body
    )

    return message.sid