from abc import ABC, abstractmethod
from notifications import Notification, EmailNotification, PushNotification
from legacy_sms import LegacySMSService
from adapters import SMSNotificationAdapter

class NotificationCreator(ABC):
    @abstractmethod
    def create_notification(self) -> Notification:
        raise NotImplementedError

    def send_notification(self, recipient: str, message: str) -> str:
        notifier = self.create_notification()
        return notifier.send(recipient, message)

class EmailCreator(NotificationCreator):
    def create_notification(self) -> Notification:
        return EmailNotification()

class SMSCreator(NotificationCreator):
    def create_notification(self) -> Notification:
        return SMSNotificationAdapter(LegacySMSService())

class PushCreator(NotificationCreator):
    def create_notification(self) -> Notification:
        return PushNotification()
