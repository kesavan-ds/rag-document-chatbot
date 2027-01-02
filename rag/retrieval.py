
from functools import lru_cache

from rag.embeddings import embed_query
from rag.vector_store import (
    load_vector_store,
    INDEX_PATH,
    METADATA_PATH
)


# Cached until either file's modification time changes
@lru_cache(maxsize=1)
def get_store(index_time, metadata_time):

    return load_vector_store()


def retrieve_documents(query, top_k=5, threshold=0.35):

    if not INDEX_PATH.exists() or not METADATA_PATH.exists():
        raise FileNotFoundError(
            "Please upload and process your documents first."
        )

    index, chunks = get_store(
        INDEX_PATH.stat().st_mtime_ns,
        METADATA_PATH.stat().st_mtime_ns
    )

    query_embedding = embed_query(query)

    scores, indices = index.search(query_embedding, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1 or score < threshold:
            continue

        results.append({
            "text": chunks[idx]["text"],
            "source": chunks[idx]["source"],
            "score": float(score)
        })

    return results