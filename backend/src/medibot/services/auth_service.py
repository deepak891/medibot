# services/auth_service.py

class AuthService:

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

    def login(
        self,
        username: str,
        password: str
    ):

        user = self.USERS.get(username)

        if not user:
            return None

        if user["password"] != password:
            return None

        return {
            "access_token": f"token-{username}",
            "token_type": "bearer",
            "role": user["role"],
            "display_name": user["display_name"]
        }