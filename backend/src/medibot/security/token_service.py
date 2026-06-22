from typing import Optional

from medibot.config.users import USERS


class TokenService:

    @staticmethod
    def get_role(
        authorization: Optional[str]
    ) -> str:

        if not authorization:
            return ""

        token = authorization.removeprefix(
            "Bearer "
        ).strip()

        if token.startswith("token-"):

            username = token[6:]

            user = USERS.get(username)

            if user:
                return user["role"]

        return "employee"