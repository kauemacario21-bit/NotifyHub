from factories import EmailCreator, SMSCreator, PushCreator

def main():
    creators = {
        "1": ("E-mail", EmailCreator()),
        "2": ("SMS", SMSCreator()),
        "3": ("Push", PushCreator()),
    }
    print("=== NotifyHub ===")
    print("1 - E-mail\n2 - SMS\n3 - Push")
    choice = input("Escolha o canal: ").strip()
    if choice not in creators:
        print("Canal inválido.")
        return
    recipient = input("Destinatário: ").strip()
    message = input("Mensagem: ").strip()
    if not recipient or not message:
        print("Destinatário e mensagem são obrigatórios.")
        return
    channel, creator = creators[choice]
    print(f"Canal selecionado: {channel}")
    print(creator.send_notification(recipient, message))

if __name__ == "__main__":
    main()
