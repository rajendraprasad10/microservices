from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="User Service")

users = {
    1: {"id": 1, "name": "Raj", "email": "raj@example.com"}
}

class User(BaseModel):
    name: str
    email: str


@app.get("/")
def health():
    return {"service": "user-service", "status": "running"}


@app.get("/users/{user_id}")
def get_user(user_id: int):
    return users.get(user_id, {"error": "User not found"})


@app.post("/users")
def create_user(user: User):
    user_id = len(users) + 1

    users[user_id] = {
        "id": user_id,
        "name": user.name,
        "email": user.email
    }

    return users[user_id]
