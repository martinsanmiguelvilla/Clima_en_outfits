from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.user import User 
from app.schemas.user import UserCreate, UserResponse
from app.schemas.user import UserUpdate
from app.services.weather import create_weather_log
from app.services.outfit import get_outfit_recommendation

router = APIRouter(tags=["users"])


@router.post("", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(
        name=user.name,
        last_name=user.last_name,
        email=user.email,
        phone_number=user.phone_number,
        whatsapp_opt_in=user.whatsapp_opt_in,
        preferred_channel=user.preferred_channel,
        city=user.city
    )
    existing_email = db.query(User).filter(User.email == user.email).first()
    existing_phone = db.query(User).filter(User.phone_number == user.phone_number).first()
    if existing_email:
        raise HTTPException(status_code=400, detail="Email already registered")
    if existing_phone:
        raise HTTPException(status_code=400, detail="Phone number already registered")
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()

@router.get("/{user_id}", response_model=UserResponse)
def read_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user     

@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    db.delete(user)
    db.commit()
    return {"message": "User deleted successfully"} 


@router.patch("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_update: UserUpdate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user_update.name is not None:
        user.name = user_update.name
    if user_update.last_name is not None:
        user.last_name = user_update.last_name
    if user_update.email is not None:
        user.email = user_update.email
    if user_update.city is not None:
        user.city = user_update.city
    if user_update.phone_number is not None:
        user.phone_number = user_update.phone_number
    if user_update.whatsapp_opt_in is not None:
        user.whatsapp_opt_in = user_update.whatsapp_opt_in
    if user_update.preferred_channel is not None:
        user.preferred_channel = user_update.preferred_channel

    db.commit()
    db.refresh(user)
    return user

@router.get("/{user_id}/weather")
def get_user_weather(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    try:
        weather_data = create_weather_log(db, user.id, user.city)
        return {
            "user_id": user.id,
            "user_name": user.name,
            "city": weather_data["city"],
            "weather": {
                "temperature": weather_data["temperature"],
                "feels_like": weather_data["feels_like"],
                "humidity": weather_data["humidity"],
                "cloudiness": weather_data["cloudiness"],
                "max_uv_index": weather_data["max_uv_index"],
                "pop": weather_data["pop"],
                "wind_speed": weather_data["wind_speed"],
                "checked_at": weather_data["checked_at"]
            }
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting weather: {str(e)}")
    

@router.get("/{user_id}/outfit")
def get_user_outfit(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    try:
        weather_data = create_weather_log(db, user.id, user.city)
        outfit_data = get_outfit_recommendation(weather_data)

        return {
            "user_id": user.id,
            "user_name": user.name,
            "city": weather_data["city"],
            "weather": {
                "temperature": weather_data["temperature"],
                "feels_like": weather_data["feels_like"],
                "humidity": weather_data["humidity"],
                "cloudiness": weather_data["cloudiness"],
                "max_uv_index": weather_data["max_uv_index"],
                "pop": weather_data["pop"],
                "wind_speed": weather_data["wind_speed"],
                "checked_at": weather_data["checked_at"]
            },
            "recommended_outfit": outfit_data["recommended_outfit"],
            "extras": outfit_data["extras"]
        }

    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting outfit: {str(e)}")