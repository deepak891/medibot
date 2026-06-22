from typing import Optional

from medibot.config.role_config import ROLE_COLLECTIONS


COLLECTION_KEYWORDS = {
    "general": [
        "policy",
        "leave",
        "handbook",
        "faq",
        "general",
        "conduct",
    ],
    "clinical": [
        "clinical",
        "diagnostic",
        "diagnosis",
        "drug",
        "treatment",
        "protocol",
        "sepsis",
        "formulary",
    ],
    "nursing": [
        "nursing",
        "icu",
        "infection",
        "ward",
        "triage",
    ],
    "billing": [
        "billing",
        "claim",
        "claims",
        "insurance",
        "invoice",
        "code",
        "revenue",
    ],
    "equipment": [
        "equipment",
        "device",
        "machine",
        "calibration",
        "maintenance",
        "manual",
    ],
}


class AuthorizationService:

    def get_allowed_collections(
        self,
        role: str
    ) -> list[str]:

        return ROLE_COLLECTIONS.get(
            role,
            []
        )

    def get_blocked_collection(
        self,
        question: str,
        role: str
    ) -> Optional[str]:

        normalized = question.lower()

        allowed = set(
            self.get_allowed_collections(role)
        )

        for collection, keywords in COLLECTION_KEYWORDS.items():

            if collection in allowed:
                continue

            if collection in normalized:
                return collection

            if any(
                keyword in normalized
                for keyword in keywords
            ):
                return collection

        return None

    def build_blocked_response(
        self,
        role: str,
        blocked_collection: str
    ):

        allowed = self.get_allowed_collections(
            role
        )

        answer = (
            f"As a {role.replace('_', ' ')}, "
            f"you do not have access to "
            f"{blocked_collection} documents. "
            f"I can only answer questions from "
            f"{', '.join(allowed)} collections."
        )

        return {
            "answer": answer,
            "sources": [
                {
                    "source_document": "RBAC Policy",
                    "section_title": "Access Scope",
                    "collection": blocked_collection
                }
            ],
            "retrieval_type": "hybrid_rag",
            "role": role,
            "blocked": True,
            "blocked_collection": blocked_collection
        }