from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
from app.config import QDRANT_URL, QDRANT_COLLECTION

client = QdrantClient(url=QDRANT_URL)


def create_collection(vector_size: int):
    collections = client.get_collections().collections
    existing_names = [collection.name for collection in collections]

    if QDRANT_COLLECTION not in existing_names:
        client.create_collection(
            collection_name=QDRANT_COLLECTION,
            vectors_config=VectorParams(
                size=vector_size,
                distance=Distance.COSINE
            )
        )
