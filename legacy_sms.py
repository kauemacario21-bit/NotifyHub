class LegacySMSService:
    def send_sms(self, phone_number: str, text: str) -> str:
        return f"[SMS - SERVIÇO LEGADO] Mensagem enviada para {phone_number}: {text}"
