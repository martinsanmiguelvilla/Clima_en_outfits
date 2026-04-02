from db import Base, engine

from models.user import User
from models.weather_logs import WeatherLog
from models.email_logs import EmailLog

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

print("Base recreada correctamente")