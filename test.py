
from rag.loader import load_folder
from rag.chunking import process_documents
from rag.embeddings import create_embeddings
from rag.vector_store import create_vector_store, load_vector_store
from rag.retrieval import retrieve_documents

from llm.model import generate_response

from memory.memory import (
    create_memory_table,
    save_message,
    get_chat_history
)


def test_loader():

    documents = load_folder("data/documents")

    assert len(documents) > 0, "No documents loaded"

    print("Loader: PASS")


def test_chunking():

    documents = load_folder("data/documents")

    chunks = process_documents(documents)

    assert len(chunks) > 0, "No chunks created"

    print("Chunking: PASS")


def test_embeddings():

    texts = ["Python is a programming language."]

    embeddings = create_embeddings(texts)

    assert embeddings.shape == (1, 384)

    print("Embeddings: PASS")


def test_vector_store():

    embeddings = create_embeddings([
        "Python is a programming language."
    ])

    chunks = [
        {
            "text": "Python is a programming language.",
            "source": "test.txt"
        }
    ]

    create_vector_store(embeddings, chunks)

    index, metadata = load_vector_store()

    assert index.ntotal == 1
    assert len(metadata) == 1

    print("Vector store: PASS")


def test_retrieval():

    results = retrieve_documents(
        "What is Python?",
        threshold=0.1
    )

    assert len(results) > 0, "No results retrieved"

    print("Retrieval: PASS")


def test_gemini():

    response = generate_response("What is Python?")

    assert response, "Empty Gemini response"

    print("Gemini: PASS")


def test_memory():

    create_memory_table()

    save_message("user", "Test message")

    history = get_chat_history(limit=1)

    assert len(history) > 0

    print("Memory: PASS")


if __name__ == "__main__":

    test_loader()
    test_chunking()
    test_embeddings()
    test_vector_store()
    test_retrieval()
    test_gemini()
    test_memory()

    print("\nAll tests completed.")
