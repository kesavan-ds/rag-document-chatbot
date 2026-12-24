
from pathlib import Path

from rag.loader import load_folder
from rag.chunking import process_documents
from rag.embeddings import create_embeddings
from rag.vector_store import create_vector_store
from rag.retrieval import retrieve_documents

from llm.model import generate_response

from memory.memory import (
    create_memory_table,
    save_message,
    get_chat_history
)


DOCUMENT_FOLDER = "data/documents"

INDEX_PATH = Path("data/processed/faiss.index")
METADATA_PATH = Path("data/processed/metadata.pkl")
PROMPT_PATH = Path("prompts/rag_prompt.txt")


def load_prompt():

    with open(PROMPT_PATH, "r", encoding="utf-8") as file:
        return file.read()


def build_knowledge_base():

    print("Loading documents...")

    documents = load_folder(DOCUMENT_FOLDER)

    if not documents:
        print("No documents found.")
        return False

    print("Creating chunks...")

    chunks = process_documents(documents)

    if not chunks:
        return False

    print("Creating embeddings...")

    texts = [chunk["text"] for chunk in chunks]

    embeddings = create_embeddings(texts)

    print("Creating FAISS index...")

    create_vector_store(embeddings, chunks)

    print("Knowledge base created successfully.")

    return True


def initialize():

    create_memory_table()

    if not INDEX_PATH.exists() or not METADATA_PATH.exists():
        return build_knowledge_base()

    print("Existing knowledge base loaded.")

    return True


def chat(question):

    results = retrieve_documents(question)

    if not results:

        answer = (
            "The information is not available "
            "in the uploaded documents."
        )

        save_message("user", question)
        save_message("assistant", answer)

        return answer

    context = "\n\n".join(
        f"Source: {item['source']}\n{item['text']}"
        for item in results
    )

    history = get_chat_history(limit=10)

    history_text = "\n".join(
        f"{role}: {message}"
        for role, message in history
    )

    prompt_template = load_prompt()

    prompt = prompt_template.format(
        context=context,
        history=history_text,
        question=question
    )

    answer = generate_response(prompt)

    save_message("user", question)
    save_message("assistant", answer)

    return answer


if __name__ == "__main__":

    if initialize():

        print("RAG Chatbot Started")

        while True:

            question = input("You: ").strip()

            if question.lower() == "exit":
                break

            if question:
                print("Assistant:", chat(question))
