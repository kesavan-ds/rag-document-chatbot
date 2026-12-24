
import faiss
import numpy as np
import pickle
from pathlib import Path


INDEX_PATH = Path("data/processed/faiss.index")
METADATA_PATH = Path("data/processed/metadata.pkl")


def create_vector_store(embeddings, chunks):

    dimension = embeddings.shape[1]

    # Create FAISS index
    index = faiss.IndexFlatIP(dimension)

    # Add embeddings
    index.add(np.array(embeddings, dtype="float32"))

    # Save index
    INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)

    faiss.write_index(index, str(INDEX_PATH))

    # Save chunk metadata
    with open(METADATA_PATH, "wb") as file:
        pickle.dump(chunks, file)

    return index


def load_vector_store():

    if not INDEX_PATH.exists() or not METADATA_PATH.exists():
        raise FileNotFoundError("FAISS index or metadata not found.")

    index = faiss.read_index(str(INDEX_PATH))

    with open(METADATA_PATH, "rb") as file:
        chunks = pickle.load(file)

    return index, chunks
