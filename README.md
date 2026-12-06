# NotifyHub — Sistema de Gerenciamento de Notificações

Projeto acadêmico em Python para demonstrar UML e Design Patterns.

## Funcionalidades
- Envio simulado por e-mail, SMS e Push.
- Seleção do canal pelo console.
- Factory Method para criar notificadores.
- Adapter para integrar um serviço legado de SMS.

## Padrões
- **Factory Method (criacional):** `NotificationCreator` define o método de fábrica; as fábricas concretas criam os notificadores.
- **Adapter (estrutural):** `SMSNotificationAdapter` adapta `send_sms(phone_number, text)` para `send(recipient, message)`.

## Execução
Requer Python 3.9 ou superior. Sem dependências externas.

```bash
python main.py
python -m unittest -v
```

O envio é simulado; não há integração real com provedores.
