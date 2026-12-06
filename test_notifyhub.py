import unittest
from factories import EmailCreator, SMSCreator, PushCreator

class NotifyHubTests(unittest.TestCase):
    def test_email(self):
        result = EmailCreator().send_notification("ana@email.com", "Olá")
        self.assertIn("[E-MAIL]", result)
        self.assertIn("ana@email.com", result)

    def test_sms_adapter(self):
        result = SMSCreator().send_notification("85999990000", "Aviso")
        self.assertIn("[SMS - SERVIÇO LEGADO]", result)
        self.assertIn("85999990000", result)

    def test_push(self):
        result = PushCreator().send_notification("device-123", "Atualização")
        self.assertIn("[PUSH]", result)
        self.assertIn("device-123", result)

if __name__ == "__main__":
    unittest.main()
