# auth_router.py

from fastapi import APIRouter, HTTPException

from medibot.models.requests import LoginRequest

router = APIRouter()

USERS = {
    "admin": {
        "password": "admin123",
        "role": "admin",
        "display_name": "System Admin"
    },
    "billing": {
        "password": "billing123",
        "role": "billing_executive",
        "display_name": "Billing User"
    },
    "employee": {
        "password": "employee123",
        "role": "employee",
        "display_name": "Employee"
    },
    "dr.mehta": {
        "password": "doctor123",
        "role": "doctor",
        "display_name": "Dr. Mehta"
    },
    "nurse.priya": {
        "password": "nurse123",
        "role": "nurse",
        "display_name": "Nurse Priya"
    },
    "billing.ravi": {
        "password": "billing123",
        "role": "billing_executive",
        "display_name": "Billing Ravi"
    },
    "tech.anand": {
        "password": "tech123",
        "role": "technician",
        "display_name": "Tech Anand"
    },
    "admin.sys": {
        "password": "admin123",
        "role": "admin",
        "display_name": "Admin Sys"
    }
}


@router.post("/login")
def login(request: LoginRequest):

    user = USERS.get(request.username)

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    if user["password"] != request.password:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    return {
        "access_token": f"token-{request.username}",
        "token_type": "bearer",
        "role": user["role"],
        "display_name": user["display_name"]
    }