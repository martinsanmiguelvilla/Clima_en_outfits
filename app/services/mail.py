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


def build_weather_email_html(
    weather: dict,
    outfit_summary: str,
    upper_body: str,
    lower_body: str,
    footwear: str,
    extras: list[str]
) -> str:
    extras_html = "".join(f"<li>{item}</li>" for item in extras)

    return f"""
    <html>
      <body>
        <h2>Clima en {weather['city']}</h2>
        <p><strong>Temperatura:</strong> {weather['temperature']}°C</p>
        <p><strong>Sensación térmica:</strong> {weather['feels_like']}°C</p>
        <p><strong>Humedad:</strong> {weather['humidity']}%</p>
        <p><strong>Probabilidad de lluvia:</strong> {weather['pop']}%</p>

        <h3>Outfit recomendado</h3>
        <p>{outfit_summary}</p>

        <ul>
          <li><strong>Parte superior:</strong> {upper_body}</li>
          <li><strong>Parte inferior:</strong> {lower_body}</li>
          <li><strong>Calzado:</strong> {footwear}</li>
        </ul>

        <h4>Extras</h4>
        <ul>
          {extras_html}
        </ul>
      </body>
    </html>
    """