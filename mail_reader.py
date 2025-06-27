import os
from imaplib import IMAP4_SSL
from email import message_from_bytes
from email.message import Message

EMAIL = os.environ.get("EMAIL")
PASSWORD = os.environ.get("PASSWORD")
IMAP_HOST = os.environ.get("IMAP_HOST", "imap.gmail.com")

def extract_text_from_email(msg: Message) -> str:
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain" and "attachment" not in str(part.get("Content-Disposition")):
                return part.get_payload(decode=True).decode(errors="ignore")
    else:
        return msg.get_payload(decode=True).decode(errors="ignore")
    return ""

def get_latest_report_email():
    with IMAP4_SSL(IMAP_HOST) as mail:
        mail.login(EMAIL, PASSWORD)
        mail.select("inbox")
        status, data = mail.search(None, '(FROM "mosko@smartlight.sk")')
        ids = data[0].split()
        result = {}

        for email_id in reversed(ids):
            status, msg_data = mail.fetch(email_id, "(RFC822)")
            raw_email = msg_data[0][1]
            msg = message_from_bytes(raw_email)
            subject = msg["Subject"] or ""
            if "report" in subject.lower():
                return {
                    "subject": subject,
                    "from": msg["From"],
                    "date": msg["Date"],
                    "body": extract_text_from_email(msg).strip()
                }

        return {"message": "Nenašiel sa žiadny report"}
