from pydantic import BaseModel
from datetime import datetime

class NotificationRequest(BaseModel):
    sender_id: int
    receiver_id: int
    message: str
    type: str # email, sms

class NotificationResponse(BaseModel):
    id: int
    sender_id: int
    receiver_id: int
    message: str
    type: str
    is_read: bool
    created_at: datetime

    class Config:
        from_attributes = True
