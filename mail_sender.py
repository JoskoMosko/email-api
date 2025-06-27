import os
import smtplib
from email.message import EmailMessage

EMAIL = os.environ.get("EMAIL")
PASSWORD = os.environ.get("PASSWORD")
SMTP_HOST = os.environ.get("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))
REPLY_TO = os.environ.get("REPLY_TO", "mosko@smartacoustic.sk")

def send_email(body: str):
    msg = EmailMessage()
    msg["Subject"] = "Vyhodnotenie reportu"
    msg["From"] = EMAIL
    msg["To"] = REPLY_TO
    msg.set_content(body)

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(EMAIL, PASSWORD)
        server.send_message(msg)
