from app.services.weather import get_weather_data, get_coordinates
from app.services.outfit import get_outfit_recommendation
from app.services.mail import send_email, build_weather_email_html
from app.services.whatsapp import send_whatsapp_message
from sqlalchemy.orm import Session
from app.models.user import User


def get_user_city_by_id(db: Session, user_id: int) -> str:
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise ValueError("Usuario no encontrado")

    if not user.city:
        raise ValueError("El usuario no tiene ciudad configurada")

    return user.city 


def notify_user(db: Session, user: User):
    city = get_user_city_by_id(db, user.id)

    coords = get_coordinates(city)
    weather = get_weather_data(coords["lat"], coords["lon"])
    weather["city"] = city

    outfit = get_outfit_recommendation(weather)

    html = build_weather_email_html(
        weather=weather,
        outfit_summary=outfit["summary"],
        upper_body=outfit["upper_body"],
        lower_body=outfit["lower_body"],
        footwear=outfit["footwear"],
        extras=outfit["extras"]
    )
    
    if user.preferred_channel == "whatsapp" and user.whatsapp_opt_in and user.phone_number:
        return send_whatsapp_message(
            to_number=user.phone_number,
            body=f"Clima para hoy en {city}: {weather['description']}, temperatura: {weather['temperature']}°C. Recomendación de outfit: {outfit['summary']}"
        )
    
    elif user.preferred_channel == "email":
        return send_email(
            to=user.email,
            subject=f"Clima y outfit recomendado para hoy en {city}",
            html=html
        )   
            
    else:
        return {
            "email": send_email(
                to=user.email,
                subject=f"Clima y outfit recomendado para hoy en {city}",
                html=html
            ),
            "whatsapp": send_whatsapp_message(
                to_number=user.phone_number,
                body=f"Clima para hoy en {city}: {weather['description']}, temperatura: {weather['temperature']}°C. Recomendación de outfit: {outfit['summary']}"
            )
        }