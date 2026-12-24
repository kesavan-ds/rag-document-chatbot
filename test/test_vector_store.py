
from rag.loader import load_folder
from rag.chunking import process_documents
from rag.embeddings import create_embeddings
from rag.vector_store import create_vector_store, load_vector_store

documents = load_folder("data/documents")

chunks = process_documents(documents)

texts = [chunk["text"] for chunk in chunks]

embeddings = create_embeddings(texts)

create_vector_store(embeddings, chunks)

index, metadata = load_vector_store()

print("Total vectors:", index.ntotal)
print("Total metadata:", len(metadata))
