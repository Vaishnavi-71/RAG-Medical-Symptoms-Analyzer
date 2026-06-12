from sentence_transformers import SentenceTransformer

from app.vectorstore.qdrant_client import client
from app.config import QDRANT_COLLECTION

model = SentenceTransformer("all-MiniLM-L6-v2")


def retrieve_similar_cases(symptoms, extracted_values, top_k=3):
    query_text = f"""
Symptoms: {', '.join(symptoms)}
Lab Findings: {', '.join(extracted_values.values())}
"""

    query_vector = model.encode(query_text).tolist()

    results = client.query_points(
        collection_name=QDRANT_COLLECTION,
        query=query_vector,
        limit=top_k
    ).points

    cases = []

    for item in results:
        cases.append({
            "score": item.score,
            "payload": item.payload
        })

    return cases