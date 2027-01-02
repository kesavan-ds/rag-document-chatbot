from rag.loader import load_folder
from rag.chunking import process_documents

chunks = process_documents(load_folder("data/documents"))

print("Total chunks:", len(chunks))

for chunk in chunks[:3]:
    print("\nLength:", len(chunk["text"]))
    print(chunk["text"])