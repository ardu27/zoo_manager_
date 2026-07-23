from fastapi import APIRouter, HTTPException, Depends
from typing import List
from sqlalchemy.orm import Session
from datetime import datetime

from Infrastructure.database import get_db
from Infrastructure.NotificationDAO import NotificationDAO
from Services.NotificationFactory import NotificationFactory
from Domain.DTOs import NotificationRequest, NotificationResponse

router = APIRouter(prefix="/notifications", tags=["Notification"])

@router.post("/send")
def send_notification(req: NotificationRequest, db: Session = Depends(get_db)):
    try:
        # Factory Method: cream notifier (simulare externa)
        notifier = NotificationFactory.create_notification(req.type)
        notifier.send(req.message)
        
        # Salvare persistenta in DB pentru frontend
        dao = NotificationDAO(db)
        entity = dao.save_notification(req.sender_id, req.receiver_id, req.message, req.type)
        
        return {"success": True, "id": entity.id}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{user_id}", response_model=List[NotificationResponse])
def get_unread_notifications(user_id: int, db: Session = Depends(get_db)):
    dao = NotificationDAO(db)
    entities = dao.get_unread_for_user(user_id)
    return entities

@router.put("/{notification_id}/read")
def mark_notification_read(notification_id: int, db: Session = Depends(get_db)):
    dao = NotificationDAO(db)
    success = dao.mark_as_read(notification_id)
    if not success:
        raise HTTPException(status_code=404, detail="Notification not found")
    return {"success": True}
