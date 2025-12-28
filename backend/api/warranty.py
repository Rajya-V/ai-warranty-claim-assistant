from fastapi import APIRouter
from warranty.checker import check_warranty

router = APIRouter()

@router.post("/check-warranty")
def check(payload: dict):
    serial = payload.get("serial_number")
    valid, result = check_warranty(serial)

    if not valid:
        return {"status": "invalid", "message": result}

    return {"status": "valid", "device": dict(result)}
