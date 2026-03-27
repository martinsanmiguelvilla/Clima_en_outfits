from fastapi import APIRouter
from app.services.weather import get_weather_data, get_coordinates

router = APIRouter(tags=["weather"])


@router.get("/{city}")
def read_weather(city: str):
    coords = get_coordinates(city)
    return get_weather_data(coords["lat"], coords["lon"])