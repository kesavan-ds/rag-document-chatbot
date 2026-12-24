
from rag.embeddings import embed_query
from rag.vector_store import load_vector_store


def retrieve_documents(query, top_k=5, threshold=0.35):

    # Load FAISS index and metadata
    index, chunks = load_vector_store()

    # Convert question into embedding
    query_embedding = embed_query(query)

    # Search FAISS
    scores, indices = index.search(query_embedding, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        # Skip invalid index
        if idx == -1:
            continue

        # Apply similarity threshold
        if score >= threshold:

            results.append({
                "text": chunks[idx]["text"],
                "source": chunks[idx]["source"],
                "score": float(score)
            })

    return results
