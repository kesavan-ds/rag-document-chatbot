from rag.loader import load_folder

documents = load_folder("data/documents")

print("Documents loaded:", len(documents))

for document in documents:
    print("\nSource:", document["source"])
    print(document["text"][:300])