
from rag.embeddings import create_embeddings

embeddings = create_embeddings(["What is RAG?", "What is FAISS?"])

print("Shape:", embeddings.shape)
print("First 5 values:", embeddings[0][:5])