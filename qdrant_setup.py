import json
from uuid import uuid4
from qdrant_client import QdrantClient, models
from sentence_transformers import SentenceTransformer
import os
from dotenv import load_dotenv

load_dotenv()

# Qdrant settings (change these in your .env file)
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

COLLECTION_NAME = "pdf_documents" # Name of the collection in Qdrant

# Sentence embedding model (turns text into numerical vectors)
EMBEDDING_MODEL = "all-MiniLM-L6-v2" # You can change this to another SentenceTransformer model

# Path to the JSONL file
JSON_FILE = "docs.jsonl"

qdrant_client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY) # init qdrant client
embedding_model = SentenceTransformer(EMBEDDING_MODEL) # init sentence transformer model

def qdrant_setup() -> None:
    """
    Creates a qdrant collection, reads documents from jsonl, embed them and upload to qdrant
    """
    # Create collection if it doesn't exist
    try:
        qdrant_client.get_collection(collection_name=COLLECTION_NAME)
        print(f"Collection '{COLLECTION_NAME}' already exists.")
    except Exception:
        print(f"Creating collection '{COLLECTION_NAME}'")
        qdrant_client.recreate_collection( # Create the collection
            collection_name=COLLECTION_NAME,
            # Set the vector search parameters
            vectors_config=models.VectorParams(
                size=embedding_model.get_sentence_embedding_dimension(), # Size of the embedding vector
                distance=models.Distance.COSINE # similarity metric
            )
        )
        print("Collection created.")

    # Load and embed documents
    points_to_upsert = []
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        for line in f:
            doc = json.loads(line)
            text_content = doc.get("text")
            
            if not text_content:
                continue

            # Embed the text and create a point for Qdrant
            vector = embedding_model.encode(text_content).tolist()
            point_id = str(uuid4()) # Generate a unique ID for the point
            points_to_upsert.append(
                models.PointStruct(
                    id=point_id,
                    vector=vector,
                    payload={"text": text_content}
                )
            )

    # Upsert points to Qdrant
    if points_to_upsert:
        print(f"Uploading {len(points_to_upsert)} documents to Qdrant")
        qdrant_client.upsert(
            collection_name=COLLECTION_NAME,
            points=points_to_upsert,
            wait=True
        )
        print("Upload complete.")
    else:
        print("No documents to upload.")


if __name__ == "__main__":
    qdrant_setup()