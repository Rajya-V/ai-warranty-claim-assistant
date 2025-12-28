from fastapi import APIRouter, HTTPException
from db.models import create_user, get_user_by_email
from utils.auth import verify_password
import uuid

router = APIRouter(prefix="/auth", tags=["Auth"])

# In-memory sessions (simple)
sessions = {}

@router.post("/signup")
def signup(payload: dict):
    email = payload["email"]
    password = payload["password"]

    if get_user_by_email(email):
        raise HTTPException(400, "User already exists")

    create_user(email, password, role="admin")
    return {"message": "Signup successful"}

@router.post("/login")
def login(payload: dict):
    email = payload["email"]
    password = payload["password"]

    user = get_user_by_email(email)
    if not user or not verify_password(password, user["password"]):
        raise HTTPException(401, "Invalid credentials")

    token = str(uuid.uuid4())
    sessions[token] = {"role": user["role"]}

    return {"token": token, "role": user["role"]}
