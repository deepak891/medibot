from medibot.services.authorization_service import AuthorizationService
from medibot.services.rag_factory import RagFactory
from medibot.services.routing_service import RoutingService


SQL_RAG_ROLES = {
    "billing_executive",
    "admin"
}


class ChatService:

    def __init__(self):

        self.authorization = AuthorizationService()

        self.routing = RoutingService()

    def answer(
        self,
        question: str,
        role: str
    ):

        blocked = self.authorization.get_blocked_collection(
            question,
            role
        )

        if blocked:

            return self.authorization.build_blocked_response(
                role,
                blocked
            )

        route = self.routing.classify(
            question
        )

        if (
            route == "analytical"
            and role in SQL_RAG_ROLES
        ):

            answer = RagFactory.sql_rag().answer(
                question=question,
                user_role=role
            )

            return {
                "answer": answer,
                "retrieval_type": "sql_rag",
                "role": role
            }

        result = RagFactory.hybrid_rag().answer(
            question=question,
            role=role
        )

        result["role"] = role

        return result