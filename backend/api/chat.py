#chat.py
from fastapi import APIRouter
from state.state_handler import handle_state
from state.conversation import State

router = APIRouter()
sessions = {}

@router.post("/chat")
def chat(payload: dict):
    user_id = payload.get("user_id", "default")
    message = payload.get("message", "")

    if user_id not in sessions:
        sessions[user_id] = {"state": State.START}

    session = sessions[user_id]
    response = handle_state(session, message)

    # 🔒 ALWAYS RETURN A STRING
    if response is None:
        response = ""

    return {"response": response}
