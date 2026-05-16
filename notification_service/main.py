import os

import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


STUDENT_N = int(os.getenv("STUDENT_N", "10"))
USER_SERVICE_URL = os.getenv(
    "USER_SERVICE_URL",
    "http://user-service-10:8000",
)

app = FastAPI(title=f"Notification Service N{STUDENT_N}")

NOTIFICATION_HISTORY = []


class AlertRequest(BaseModel):
    user_id: int
    message: str


@app.get("/")
def root():
    return {
        "student_id": STUDENT_N,
        "service": "Notification Service",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "student_id": STUDENT_N,
        "service": "Notification Service",
        "status": "healthy",
    }


@app.post("/send-alert")
def send_alert(alert: AlertRequest):
    try:
        response = requests.get(
            f"{USER_SERVICE_URL}/users/{alert.user_id}/contact",
            timeout=5,
        )
    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=503,
            detail={
                "student_id": STUDENT_N,
                "error": "User Profile Service is unavailable",
            },
        )

    if response.status_code == 404:
        raise HTTPException(
            status_code=404,
            detail={
                "student_id": STUDENT_N,
                "error": "User not found",
            },
        )

    if response.status_code != 200:
        raise HTTPException(
            status_code=502,
            detail={
                "student_id": STUDENT_N,
                "error": "Unexpected response from User Profile Service",
            },
        )

    contact_data = response.json()

    notification = {
        "id": len(NOTIFICATION_HISTORY) + 1,
        "user_id": alert.user_id,
        "recipient_name": contact_data["name"],
        "recipient_email": contact_data["email"],
        "recipient_phone": contact_data["phone"],
        "message": alert.message,
        "status": "sent",
    }

    NOTIFICATION_HISTORY.append(notification)

    return {
        "student_id": STUDENT_N,
        "message": "Alert successfully sent",
        "notification": notification,
    }


@app.get("/history")
def get_history():
    return {
        "student_id": STUDENT_N,
        "notifications": NOTIFICATION_HISTORY,
    }
