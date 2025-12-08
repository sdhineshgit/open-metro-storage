from fastapi import APIRouter
import subprocess

router = APIRouter(prefix="/drbd", tags=["DRBD"])

@router.get("/status")
def drbd_status():
    # Later this will run real: drbdadm status
    return {
        "resource": "r0",
        "role": "Primary",
        "peer": "Secondary",
        "state": "UpToDate"
    }

