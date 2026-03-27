import os
import requests
from dotenv import load_dotenv

load_dotenv()

RESEND_API_KEY = os.getenv("RESEND_API_KEY")


def send_email(to: str, subject: str, html: str):
    url = "https://api.resend.com/emails"

    headers = {
        "Authorization": f"Bearer {RESEND_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "from": "Clima App <onboarding@resend.dev>",
        "to": [to],
        "subject": subject,
        "html": html
    }

    response = requests.post(url, json=data, headers=headers)
    return response.json()


def build_weather_email_html(weather: dict, outfit: str) -> str:
    return f"""
    <h1>Clima de hoy en {weather['city']}</h1>
    <p><strong>Temperatura:</strong> {weather['temperature']}°C</p>
    <p><strong>Sensación térmica:</strong> {weather['feels_like']}°C</p>
    <p><strong>Humedad:</strong> {weather['humidity']}%</p>
    <p><strong>Viento:</strong> {weather['wind_speed']} km/h</p>
    <p><strong>Estado:</strong> {weather['description']}</p>

    <h2>Recomendación de vestimenta</h2>
    <p>{outfit}</p>
    """