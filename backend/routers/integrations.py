from fastapi import APIRouter

router = APIRouter()


@router.get("/status")
def status():
    # Will expand with Gmail + Calendar sync endpoints
    return {
        "gmail": "not connected",
        "calendar": "not connected",
    }
