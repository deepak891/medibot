import logging

from medibot.config.settings import EMBED_MODEL

logger = logging.getLogger(__name__)


class RoutingService:

    def __init__(self):
        self.router = None

    def _get_router(self):

        if self.router is not None:
            return self.router

        from semantic_router import Route
        from semantic_router.routers import SemanticRouter
        from semantic_router.encoders import HuggingFaceEncoder

        analytical_route = Route(
            name="analytical",
            utterances=[
                "How many patients were admitted this month",
                "What is total revenue",
                "Count all claims",
                "Average claim amount",
                "How many invoices",
                "Show me pending claims",
                "List denied claims",
                "Give me ICU occupancy",
                "What percentage of claims are pending",
                "How many lab tests were ordered",
            ]
        )

        encoder = None

        for model_name in [
            "Qwen/Qwen3-Embedding-0.6B",
            EMBED_MODEL
        ]:
            try:

                logger.info(
                    "Loading semantic router model %s",
                    model_name
                )

                encoder = HuggingFaceEncoder(
                    name=model_name
                )

                break

            except Exception as ex:

                logger.warning(
                    "Failed to load %s : %s",
                    model_name,
                    ex
                )

        if encoder is None:
            raise RuntimeError(
                "Could not initialize Semantic Router"
            )

        self.router = SemanticRouter(
            encoder=encoder,
            routes=[analytical_route],
            auto_sync="local"
        )

        return self.router

    def classify(
        self,
        question: str
    ) -> str:

        try:

            router = self._get_router()

            result = router(question)

            if result:
                return result.name

        except Exception as ex:

            logger.exception(
                "Semantic Router Error"
            )

        return "knowledge"