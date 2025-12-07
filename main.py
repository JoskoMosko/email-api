from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from mail_reader import get_latest_report_email
from mail_sender import send_email
from snake_game import SNAKE_GAME_HTML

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


@app.get("/hadik", response_class=HTMLResponse)
def get_snake_game():
    return HTMLResponse(content=SNAKE_GAME_HTML)
