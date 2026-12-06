from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, recipient: str, message: str) -> str:
        raise NotImplementedError

class EmailNotification(Notification):
    def send(self, recipient: str, message: str) -> str:
        return f"[E-MAIL] Mensagem enviada para {recipient}: {message}"

class PushNotification(Notification):
    def send(self, recipient: str, message: str) -> str:
        return f"[PUSH] Notificação enviada ao dispositivo {recipient}: {message}"
