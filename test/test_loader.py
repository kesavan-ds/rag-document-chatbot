from rag.loader import load_folder

documents = load_folder("data/documents")

print("Total documents:", len(documents))

for doc in documents:
    print("\nSource:", doc["source"])
    print(doc["text"][:300])