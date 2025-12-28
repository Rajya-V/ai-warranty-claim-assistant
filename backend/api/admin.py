
from fastapi import APIRouter, Header, HTTPException
from db.models import get_all_claims, update_claim_status
from api.auth import sessions

router = APIRouter(prefix="/admin", tags=["Admin"])

def verify_admin(token: str):
    if token not in sessions or sessions[token]["role"] != "admin":
        raise HTTPException(403, "Not authorized")

@router.get("/claims")
def list_claims(authorization: str = Header(...)):
    verify_admin(authorization)
    return get_all_claims()


router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/claims")
def list_claims():
    return get_all_claims()

@router.post("/claims/{claim_id}/status")
def change_status(claim_id: int, status: str):
    update_claim_status(claim_id, status)
    return {"message": "Status updated"}
