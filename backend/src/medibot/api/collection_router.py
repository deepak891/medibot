# api/routers/collection_router.py

from fastapi import APIRouter
from medibot.config.role_config import (
    ROLE_COLLECTIONS
)

router = APIRouter()


@router.get(
    "/collections/{role}"
)
def collections(
    role: str
):

    return {
        "role": role,
        "collections":
            ROLE_COLLECTIONS.get(
                role,
                []
            )
    }