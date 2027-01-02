from rag.retrieval import retrieve_documents

results = retrieve_documents("What is RAG?")

print("Results:", len(results))

for result in results:
    print("\nScore:", round(result["score"], 2))
    print("Source:", result["source"])
    print(result["text"][:300])