
from sentence_transformers import SentenceTransformer
import os
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = os.getenv(
    "EMBEDDING_MODEL",
    "all-MiniLM-L6-v2"
)

embedding_model = None


def get_embedding_model():

    global embedding_model

    if embedding_model is None:
        embedding_model = SentenceTransformer(MODEL_NAME)

    return embedding_model


def create_embeddings(texts):

    model = get_embedding_model()

    return model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )


def embed_query(query):

    model = get_embedding_model()

    return model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )
