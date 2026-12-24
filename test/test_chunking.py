
from rag.loader import load_folder
from rag.chunking import process_documents

documents = load_folder("data/documents")

chunks = process_documents(documents)

print("Total chunks:", len(chunks))

for chunk in chunks[:3]:
    print("\nSource:", chunk["source"])
    print("Text:", chunk["text"])
