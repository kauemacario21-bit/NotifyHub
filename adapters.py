from notifications import Notification
from legacy_sms import LegacySMSService

class SMSNotificationAdapter(Notification):
    def __init__(self, sms_service: LegacySMSService):
        self._sms_service = sms_service

    def send(self, recipient: str, message: str) -> str:
        return self._sms_service.send_sms(recipient, message)
