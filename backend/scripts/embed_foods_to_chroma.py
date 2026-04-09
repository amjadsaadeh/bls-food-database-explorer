"""Embed food names into ChromaDB using paraphrase-multilingual-MiniLM-L12-v2.

Reads food names and bls_codes from the SQLite database, encodes the names
as vector embeddings, and stores them in ChromaDB. The bls_code is stored as
metadata alongside the vector — it is not part of the embedding itself.

Run from the backend/ directory:
    python scripts/embed_foods_to_chroma.py
"""

import os
import sys

# Allow running from backend/ directory
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from tqdm import tqdm
from sentence_transformers import SentenceTransformer
import chromadb

from app.database import SessionLocal
from app.models import Food

CHROMA_PATH = "./chroma_db"
COLLECTION_NAME = "foods"
MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"
BATCH_SIZE = 512


def embed_foods() -> None:
    print("Loading model...")
    model = SentenceTransformer(MODEL_NAME)

    print("Reading foods from database...")
    session = SessionLocal()
    try:
        foods = session.query(Food.bls_code, Food.name).all()
    finally:
        session.close()

    if not foods:
        print("No foods found in the database.")
        return

    print(f"Found {len(foods)} foods.")

    chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = chroma_client.get_or_create_collection(name=COLLECTION_NAME)

    for batch_start in tqdm(range(0, len(foods), BATCH_SIZE), desc="Embedding batches"):
        batch = foods[batch_start : batch_start + BATCH_SIZE]

        ids = [food.bls_code for food in batch]
        names = [food.name for food in batch]
        metadatas = [{"bls_code": food.bls_code} for food in batch]

        embeddings = model.encode(names, show_progress_bar=False).tolist()

        collection.upsert(
            ids=ids,
            documents=names,
            embeddings=embeddings,
            metadatas=metadatas,
        )

    print(f"Done. {len(foods)} foods stored in ChromaDB at '{CHROMA_PATH}'.")


if __name__ == "__main__":
    embed_foods()
