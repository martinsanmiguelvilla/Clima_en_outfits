import os
import json
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_outfit_recommendation(weather: dict) -> dict:
    prompt = f"""
Sos un asesor de vestimenta.

En base al clima, devolvé únicamente un JSON válido con esta estructura:
{{
  "upper_body": "string",
  "lower_body": "string",
  "footwear": "string",
  "extras": ["string", "string"],
  "summary": "string"
}}

Datos del clima:
- Ciudad: {weather.get("city")}
- Temperatura actual: {weather.get("temperature")}°C
- Sensación térmica: {weather.get("feels_like")}°C
- Humedad: {weather.get("humidity")}%
- Nubosidad: {weather.get("cloudiness")}%
- Probabilidad de lluvia: {weather.get("pop")}
- Velocidad del viento: {weather.get("wind_speed")} m/s
- Índice UV: {weather.get("uv_index")}
- Descripción general: {weather.get("description", "Sin descripción")}

Reglas:
- Pensá en ropa cotidiana urbana
- Si hay lluvia probable, considerar paraguas o campera impermeable
- Si hace calor y alto UV, considerar lentes de sol o protector solar
- Si hace frío o viento, considerar abrigo
- Devolver solo JSON, sin texto extra
"""

    response = client.responses.create(
        model="gpt-5.4",
        input=prompt
    )

    content = response.output_text.strip()
    return json.loads(content)