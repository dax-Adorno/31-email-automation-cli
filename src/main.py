import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv


load_dotenv()

EMAIL_MODE = os.getenv("EMAIL_MODE", "simulation").lower()
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))


def simulate_email(to_email: str, subject: str, body: str) -> None:
    print("\n--- EMAIL SIMULATION ---")
    print(f"From: {EMAIL_ADDRESS or 'demo@example.com'}")
    print(f"To: {to_email}")
    print(f"Subject: {subject}")
    print("Body:")
    print(body)
    print("\nResultado: email simulado correctamente.")


def send_email_real(to_email: str, subject: str, body: str) -> None:
    if not EMAIL_ADDRESS or not EMAIL_PASSWORD:
        print("Faltan credenciales en el archivo .env")
        return

    message = EmailMessage()
    message["From"] = EMAIL_ADDRESS
    message["To"] = to_email
    message["Subject"] = subject
    message.set_content(body)

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT, timeout=20) as smtp:
            smtp.ehlo()
            smtp.starttls()
            smtp.ehlo()
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(message)

        print("Email enviado correctamente.")

    except smtplib.SMTPAuthenticationError:
        print("Error de autenticación con Gmail.")
        print("Usa una App Password en EMAIL_PASSWORD, no tu contraseña normal.")
    except Exception as error:
        print("No se pudo enviar el email.")
        print(f"Detalle técnico: {error}")


def process_email(to_email: str, subject: str, body: str) -> None:
    if EMAIL_MODE == "simulation":
        simulate_email(to_email, subject, body)
    elif EMAIL_MODE == "smtp":
        send_email_real(to_email, subject, body)
    else:
        print(f"Modo inválido: {EMAIL_MODE}")
        print("Usa EMAIL_MODE=simulation o EMAIL_MODE=smtp")


def main() -> None:
    print("=" * 50)
    print("         EMAIL AUTOMATION CLI")
    print("=" * 50)
    print(f"Mode: {EMAIL_MODE}")

    to_email = input("Destinatario: ").strip()
    subject = input("Asunto: ").strip()
    body = input("Mensaje: ").strip()

    if not to_email or not subject or not body:
        print("Todos los campos son obligatorios.")
        print("Portfolio: https://dax-adorno.github.io/")
        return

    process_email(to_email, subject, body)

    print("Portfolio: https://dax-adorno.github.io/")


if __name__ == "__main__":
    main()