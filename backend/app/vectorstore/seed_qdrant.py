import json
import uuid
from pathlib import Path

from sentence_transformers import SentenceTransformer
from qdrant_client.models import PointStruct

from app.vectorstore.qdrant_client import client, create_collection
from app.config import QDRANT_COLLECTION

model = SentenceTransformer("all-MiniLM-L6-v2")


def build_text(record: dict) -> str:
    return f"""
Disease: {record['disease_name']}
Symptoms: {', '.join(record['symptoms'])}
Lab Findings: {', '.join(record['common_lab_findings'])}
Risk Level: {record['risk_level']}
Description: {record['description']}
Recommended Action: {record['recommended_action']}
"""


def seed_data():
    data_path = Path(__file__).resolve().parents[1] / "data" / "diseases.json"

    with open(data_path, "r", encoding="utf-8") as file:
        diseases = json.load(file)

    vector_size = model.get_sentence_embedding_dimension()
    create_collection(vector_size)

    points = []

    for record in diseases:
        text = build_text(record)
        vector = model.encode(text).tolist()

        points.append(
            PointStruct(
                id=str(uuid.uuid4()),
                vector=vector,
                payload=record
            )
        )

    client.upsert(collection_name=QDRANT_COLLECTION, points=points)

    print("Disease sample data inserted into Qdrant successfully.")


if __name__ == "__main__":
    seed_data()
