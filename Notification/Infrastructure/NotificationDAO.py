from sqlalchemy.orm import Session
from Infrastructure.NotificationEntity import NotificationEntity
from typing import List

class NotificationDAO:
    def __init__(self, session: Session):
        self.session = session

    def save_notification(self, sender_id: int, receiver_id: int, message: str, type: str) -> NotificationEntity:
        entity = NotificationEntity(
            sender_id=sender_id,
            receiver_id=receiver_id,
            message=message,
            type=type,
            is_read=False
        )
        self.session.add(entity)
        self.session.commit()
        self.session.refresh(entity)
        return entity

    def get_unread_for_user(self, receiver_id: int) -> List[NotificationEntity]:
        return self.session.query(NotificationEntity).filter(
            NotificationEntity.receiver_id == receiver_id,
            NotificationEntity.is_read == False
        ).order_by(NotificationEntity.created_at.desc()).all()

    def mark_as_read(self, notification_id: int) -> bool:
        entity = self.session.query(NotificationEntity).filter(NotificationEntity.id == notification_id).first()
        if entity:
            entity.is_read = True
            self.session.commit()
            return True
        return False
