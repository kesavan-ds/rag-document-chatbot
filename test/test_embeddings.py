
from rag.embeddings import create_embeddings

texts = [
    "Python is a programming language.",
    "Machine learning uses data to make predictions."
]

vectors = create_embeddings(texts)

print("Embedding shape:", vectors.shape)
print("First vector:", vectors[0][:5])
