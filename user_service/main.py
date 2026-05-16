import os

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


STUDENT_N = int(os.getenv("STUDENT_N", "10"))
BASE_USER_ID = STUDENT_N * 100

app = FastAPI(title=f"User Profile Service N{STUDENT_N}")


class UserCreate(BaseModel):
    name: str
    email: str
    phone: str


USERS = {
    BASE_USER_ID + 1: {
        "id": BASE_USER_ID + 1,
        "name": "Artur Panchenko",
        "email": "artur@example.com",
        "phone": "+380991112233",
    },
    BASE_USER_ID + 2: {
        "id": BASE_USER_ID + 2,
        "name": "Nadiia Kovalenko",
        "email": "nadiia@example.com",
        "phone": "+380991112244",
    },
}


@app.get("/")
def root():
    return {
        "student_id": STUDENT_N,
        "service": "User Profile Service",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "student_id": STUDENT_N,
        "service": "User Profile Service",
        "status": "healthy",
    }


@app.post("/users")
def create_user(user: UserCreate):
    new_id = max(USERS.keys(), default=BASE_USER_ID) + 1

    new_user = {
        "id": new_id,
        "name": user.name,
        "email": user.email,
        "phone": user.phone,
    }

    USERS[new_id] = new_user

    return {
        "student_id": STUDENT_N,
        "message": "User successfully registered",
        "user": new_user,
    }


@app.get("/users")
def get_users():
    return {
        "student_id": STUDENT_N,
        "users": list(USERS.values()),
    }


@app.get("/users/{user_id}/contact")
def get_user_contact(user_id: int):
    if user_id not in USERS:
        raise HTTPException(
            status_code=404,
            detail={
                "student_id": STUDENT_N,
                "error": "User not found",
            },
        )

    user = USERS[user_id]

    return {
        "student_id": STUDENT_N,
        "user_id": user["id"],
        "name": user["name"],
        "email": user["email"],
        "phone": user["phone"],
    }
