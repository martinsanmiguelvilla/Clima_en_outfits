from fastapi import APIRouter
from app.services.weather import get_weather_data, get_coordinates
from app.services.outfit import get_outfit_recommendation

router = APIRouter(tags=["outfit"])

@router.get("/{city}")
def read_outfit(city: str):
    coords = get_coordinates(city)
    weather = get_weather_data(coords["lat"], coords["lon"])
    weather["city"] = coords["name"]
    return get_outfit_recommendation(weather)   