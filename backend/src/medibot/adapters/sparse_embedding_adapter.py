from fastembed import SparseTextEmbedding
from qdrant_client.models import SparseVector

class SparseEmbeddingAdapter:

    def __init__(self):
        self.model = SparseTextEmbedding(
            model_name="Qdrant/bm25"
        )

    def embed(self, text: str):

        embedding = list(
            self.model.embed([text])
        )[0]

        return SparseVector(
            indices=embedding.indices.tolist(),
            values=embedding.values.tolist()
        )