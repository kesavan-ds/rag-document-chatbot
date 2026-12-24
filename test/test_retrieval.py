
from rag.retrieval import retrieve_documents

query = "Whatis news about to day"

results = retrieve_documents(query)

if results:

    for result in results:

        print("\nSimilarity:", result["score"])
        print("Source:", result["source"])
        print("Content:", result["text"])

else:
    print("No relevant documents found.")
