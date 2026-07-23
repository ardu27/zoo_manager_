from abc import ABC, abstractmethod

class Notifier(ABC):
    @abstractmethod
    def send(self, message: str) -> bool:
        pass

class EmailNotifier(Notifier):
    def send(self, message: str) -> bool:
        # Doar afisare/simulare
        print(f"[EmailNotifier SIMULATION] Email Notification: {message}")
        return True

class SMSNotifier(Notifier):
    def send(self, message: str) -> bool:
        # Doar afisare/simulare
        print(f"[SMSNotifier SIMULATION] SMS Notification: {message}")
        return True

class NotificationFactory:
    @staticmethod
    def create_notification(type: str) -> Notifier:
        if type.lower() == 'email':
            return EmailNotifier()
        elif type.lower() == 'sms':
            return SMSNotifier()
        else:
            raise ValueError(f"Unknown notification type: {type}")
