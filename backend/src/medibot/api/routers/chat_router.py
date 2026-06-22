from typing import Optional

from fastapi import APIRouter
from fastapi import Header
from fastapi import HTTPException

from medibot.models.chat_requests import ChatRequest
from medibot.security.token_service import TokenService
from medibot.services.chat_service import ChatService

router = APIRouter()

chat_service = ChatService()


@router.post("/chat")
def chat(
    request: ChatRequest,
    authorization: Optional[str] = Header(None)
):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question must not be empty"
        )

    print(f"authorization {authorization}")
    role = TokenService.get_role(
        authorization
    )

    if not role:
        role = request.role.strip()
    print(f"Question:  {question}")
    print(f"Role:  {role}")

    return chat_service.answer(
        question=question,
        role=role
    )