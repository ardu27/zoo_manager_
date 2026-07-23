import httpx
from abc import ABC, abstractmethod
from Domain.User import User

class IObserver(ABC):
    @abstractmethod
    def update(self, user: User, change_type: str):
        pass

class Subject:
    def __init__(self):
        self._observers = []

    def attach(self, observer: IObserver):
        self._observers.append(observer)

    def notify(self, user: User, change_type: str):
        for observer in self._observers:
            observer.update(user, change_type)

class NotificationServiceObserver(IObserver):
    def update(self, user: User, change_type: str):
        print(f"[Observer] Calling Notification Service for {user.username}")
        # The URL would normally come from environment variables
        notification_url = "http://localhost:8001/notifications/send"
        
        message = f"Contul tău a fost modificat de un administrator. Type: {change_type}"
        
        try:
            with httpx.Client() as client:
                # Simulam notificarea via IAM care declanseaza Notification microservice
                client.post(notification_url, json={
                    "sender_id": 1, # Presupunem ca adminul (ID 1) face modificarea
                    "receiver_id": user.id,
                    "message": message,
                    "type": "email" # default pe email pentru notificari de sistem
                })
        except Exception as e:
            print(f"[Observer] Failed to contact Notification Service: {e}")
