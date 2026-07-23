from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Enum
from Infrastructure.database import Base
from datetime import datetime

class NotificationEntity(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    sender_id = Column(Integer, nullable=False)
    receiver_id = Column(Integer, nullable=False)
    message = Column(String(1000), nullable=False)
    type = Column(String(50), nullable=False) # 'email' sau 'sms'
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
