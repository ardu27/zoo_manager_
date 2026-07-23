from Domain.DAOContracts.INotification import INotification

class EmailNotification(INotification):
    def send(self, recipient: str, message: str) -> bool:
        print(f"[Email] Sending email to {recipient}: {message}")
        return True

class SmsNotification(INotification):
    def send(self, recipient: str, message: str) -> bool:
        print(f"[SMS] Sending SMS to {recipient}: {message}")
        return True

class WhatsAppNotification(INotification):
    def send(self, recipient: str, message: str) -> bool:
        print(f"[WhatsApp] Sending WhatsApp message to {recipient}: {message}")
        return True
