from pydantic import BaseModel

class OutfitResponse(BaseModel):
    city: str | None
    weather_summary: dict
    recommended_outfit: list[str]
    extras: list[str]