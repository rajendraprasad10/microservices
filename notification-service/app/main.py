from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Notification Service")

class Notification(BaseModel):
    message: str


@app.get("/")
def health():
    return {
        "service": "notification-service",
        "status": "running"
    }


@app.post("/notify")
def send_notification(notification: Notification):
    return {
        "message": "Notification sent successfully",
        "data": notification
    }
