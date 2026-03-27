from fastapi import FastAPI
from app.db import Base, engine
from app.models.user import User
from app.models.weather_logs import WeatherLog
from app.models.email_logs import EmailLog
from app.routers.users import router as users_router
from app.routers.weather import router as weather_router
from app.routers.outfit import router as outfit_router
from app.routers.notification import router as notification_router
from fastapi import APIRouter
from app.services.mail import send_email


app = FastAPI(title="Weather Outfit API")

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Weather Outfit API is running"}

app.include_router(users_router, prefix="/users", tags=["users"])
app.include_router(weather_router, prefix="/weather", tags=["weather"])
app.include_router(outfit_router, prefix="/outfit", tags=["outfit"])
app.include_router(notification_router, prefix="/notifications", tags=["notifications"])


router = APIRouter()