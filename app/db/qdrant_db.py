
from app.embeddings.generator import create_embedding
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

import uuid


client = QdrantClient("localhost",port=6333)

collection_name = "pdf_data"

if not client.collection_exists(collection_name):
    client.create_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE
        )
    )
    print(f"Collection have been created {collection_name}")
else:
    print(f"Collection {collection_name} is already exist.!")

def insert_data(text_chunk:str, doc_name:str):
    real_vector=create_embedding(text_chunk)
    point_id = str(uuid.uuid4())

    client.upsert(
        collection_name=collection_name,
        points=[
            PointStruct(
                id=point_id,
                vector=real_vector,
                payload={
                    "source":doc_name,
                    "text":text_chunk
                }
            )
        ]
    )
    print(f"Inserted chunk from {doc_name} successfully")

def search_db(query_text:str, limit:int=3):
    query_vector = create_embedding(query_text)

    search_results=client.query_points(
        collection_name=collection_name,
        query=query_vector,
        limit=limit
    ).points

    for result in search_results:
        score = round(result.score,4)
        text = result.payload.get("text","No text found")
        source = result.payload.get("source","Unkown")

        print(f"\n Score: {score} | Source: {source}")
        print(text)

if __name__ == "__main__":
    q="Who published this RFP?"
    search_db(q)