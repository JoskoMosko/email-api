from fastapi import FastAPI, Request
from mail_reader import get_latest_report_email
from mail_sender import send_email

app = FastAPI()

@app.get("/maily")
def read_latest_report():
    return get_latest_report_email()

@app.post("/odosli")
async def send_reply(request: Request):
    data = await request.json()
    body = data.get("body")
    if not body:
        return {"error": "Missing email body"}
    send_email(body)
    return {"message": "E-mail odoslaný"}
