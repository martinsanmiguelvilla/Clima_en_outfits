from app.services.weather import get_weather_data, get_coordinates
from app.services.outfit import get_outfit_recommendation
from app.services.mail import send_email, build_weather_email_html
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
    html = build_weather_email_html(weather, outfit)

    return send_email(
        to=user.email,
        subject=f"Clima y vestimenta para {city}",
        html=html
    )