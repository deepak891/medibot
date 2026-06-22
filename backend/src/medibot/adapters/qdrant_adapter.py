from unittest import result
from uuid import uuid4
from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    PointStruct,
    VectorParams,
    SparseVectorParams,
    Filter,
    FieldCondition,
    MatchAny,
    MatchValue,
    Prefetch,
    FusionQuery,
    Fusion
)

from medibot.config.qdrant_config import (
    COLLECTION_NAME,
    VECTOR_SIZE
)
from qdrant_client.models import SparseVector

from qdrant_client.models import ( Filter, FieldCondition, MatchAny, MatchValue)

from medibot.models.document_chunk import DocumentChunk


class QdrantAdapter:
    _client = None

    def __init__(self):
        if QdrantAdapter._client is None:
            QdrantAdapter._client = QdrantClient(
                path="./qdrant_data"
            )
        self.client = QdrantAdapter._client


    def create_collection(self):
        collections = self.client.get_collections()
        existing = [c.name for c in collections.collections]

        if COLLECTION_NAME in existing:
            return

        self.client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config={
                "dense": VectorParams(
                    size=VECTOR_SIZE,
                    distance=Distance.COSINE
                )
            },
            sparse_vectors_config={
                "sparse": SparseVectorParams()
            }
        )

    def insert_chunk(
            self,
            chunk: DocumentChunk,
            embedding: list[float],
            sparse_embedding
    ):
        sparse_vector = SparseVector(
            indices=sparse_embedding.indices,
            values=sparse_embedding.values
        )

        point = PointStruct(
            id=str(uuid4()),
            vector={
                "dense": embedding,
                "sparse": sparse_vector
            },
            payload={
                "text": chunk.text,
                "section_title": chunk.section_title,
                "source_document": chunk.source_document,
                "collection": chunk.collection,
                "access_roles": chunk.access_roles,
                "chunk_type": chunk.chunk_type,
                "is_public": chunk.is_public,
                "page_number": chunk.page_number

            }
        )

        self.client.upsert(
            collection_name=COLLECTION_NAME,
            points=[point]
        )

    def search(
            self,
            dense_embedding: list[float],
            sparse_embedding,
            user_role: str,
            limit: int = 5
    ):

        role_filter = Filter(
            should=[
                FieldCondition(
                    key="is_public",
                    match=MatchValue(value=True)
                ),
                FieldCondition(
                    key="access_roles",
                    match=MatchAny(any=[user_role])
                )
            ]
        )

        results = self.client.query_points(
            collection_name=COLLECTION_NAME,

            prefetch=[
                Prefetch(
                    query=dense_embedding,
                    using="dense",
                    limit=20,
                    filter=role_filter
                ),
                Prefetch(
                    query=sparse_embedding,
                    using="sparse",
                    limit=20,
                    filter=role_filter
                )
            ],

            query=FusionQuery(
                fusion=Fusion.RRF
            ),

            limit=limit
        )

        print("\n===== RBAC DEBUG =====")

        for point in results.points:
            print(
                point.payload.get("source_document"),
                point.payload.get("access_roles")
            )

        return results.points

    def recreate_collection(self):

        print("=== EXISTING COLLECTIONS ===")

        collections = self.client.get_collections()

        for c in collections.collections:
            print(c.name)

        if COLLECTION_NAME in [c.name for c in collections.collections]:
            print(f"Deleting collection: {COLLECTION_NAME}")

            self.client.delete_collection(
                collection_name=COLLECTION_NAME
            )

            for c in collections.collections:
                print(c.name)
            print("Delete completed")

        print(f"Creating collection: {COLLECTION_NAME}")

        self.client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config={
                "dense": VectorParams(
                    size=VECTOR_SIZE,
                    distance=Distance.COSINE
                )
            },
            sparse_vectors_config={
                "sparse": SparseVectorParams()
            }
        )

        print("Create completed")

    def close(self):
        self.client.close()