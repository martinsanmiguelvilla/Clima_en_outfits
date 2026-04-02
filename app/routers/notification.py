from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models.user import User
from app.services.notification import notify_user

router = APIRouter()

@router.post("/notify/{user_id}")
def notify_user_route(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    result = notify_user(db, user)
    if user.preferred_channel == "whatsapp" and user.whatsapp_opt_in and user.phone_number:
        return {"message": "Mensaje de WhatsApp enviado", "result": result}
    elif user.preferred_channel == "email":
        return {"message": "Email enviado", "result": result}