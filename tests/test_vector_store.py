from rag.vector_store import load_vector_store

index, chunks = load_vector_store()

print("Vectors:", index.ntotal)
print("Dimension:", index.d)
print("Chunks:", len(chunks))