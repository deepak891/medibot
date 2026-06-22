# config/role_config.py

ROLE_COLLECTIONS = {
    "doctor": [
        "general",
        "clinical",
        "nursing"
    ],
    "nurse": [
        "general",
        "clinical",
        "nursing"
    ],
    "billing_executive": [
        "general",
        "billing"
    ],
    "technician": [
        "general",
        "equipment"
    ],
    "admin": [
        "general",
        "clinical",
        "nursing",
        "billing",
        "equipment"
    ]
}
