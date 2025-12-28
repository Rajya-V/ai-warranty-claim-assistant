from fastapi import APIRouter
from db.models import create_claim, get_claim_by_id

# IMPORTANT: prefix must match frontend
router = APIRouter(prefix="/api/claims", tags=["claims"])


# -------------------------------
# CHECK CLAIM STATUS (USER SIDE)
# -------------------------------
@router.get("/{claim_id}/status")
def get_claim_status(claim_id: int):
    claim = get_claim_by_id(claim_id)

    if not claim:
        return {"status": "Not Found"}

    return {
        "status": claim["claim_status"]
    }


# -------------------------------
# SUBMIT CLAIM
# -------------------------------
@router.post("/claim")
def submit_claim(payload: dict):
    device_id = payload["device_id"]
    issue = payload["issue"]

    # 🔥 MUST return claim_id
    claim_id = create_claim(device_id, issue)

    return {
        "status": "success",
        "claim_id": claim_id,
        "message": "Claim submitted successfully"
    }
