import re
from pathlib import Path
from time import perf_counter

from rag.loader import load_folder
from rag.chunking import process_documents
from rag.embeddings import create_embeddings
from rag.vector_store import (
    create_vector_store,
    INDEX_PATH,
    METADATA_PATH
)
from rag.retrieval import retrieve_documents
from llm.model import generate_response
from memory.memory import (
    create_memory_table,
    save_message,
    get_chat_history
)


DOCUMENT_FOLDER = Path("data/documents")
PROMPT_PATH = Path("prompts/rag_prompt.txt")

FOLLOW_UP_WORDS = {
    "it", "its", "this", "that", "they", "them", "their",
    "those", "these", "there", "he", "him", "his", "she", "her"
}


def load_prompt():

    return PROMPT_PATH.read_text(encoding="utf-8")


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

    print(f"Creating embeddings for {len(chunks)} chunks...")
    embeddings = create_embeddings([chunk["text"] for chunk in chunks])

    create_vector_store(embeddings, chunks)
    print("Knowledge base created successfully.")

    return True


def needs_rebuild():

    if not INDEX_PATH.exists() or not METADATA_PATH.exists():
        return True

    index_time = INDEX_PATH.stat().st_mtime

    for path in DOCUMENT_FOLDER.rglob("*"):

        if path.is_file():
            info = path.stat()

            if max(info.st_mtime, info.st_ctime) > index_time:
                return True

    return False


def initialize():

    create_memory_table()

    if needs_rebuild():
        return build_knowledge_base()

    print("Existing knowledge base loaded.")

    return True


def rewrite_query(question, history):

    if not history:
        return question

    text = question.lower()
    words = set(re.findall(r"[a-z]+", text))

    is_follow_up = (
        words & FOLLOW_UP_WORDS
        or text.startswith(("what about", "how about", "and "))
    )

    if not is_follow_up:
        return question

    history_text = "\n".join(
        f"{role}: {message}"
        for role, message in history[-6:]
    )

    prompt = f"""
Rewrite the latest question as a standalone question.

Conversation:
{history_text}

Question: {question}

Return only the rewritten question.
"""

    try:
        return generate_response(prompt).strip()

    except RuntimeError as e:
        print(f"Rewrite failed: {e}")
        return question


def chat(question, session_id="default", user_id="default"):

    history = get_chat_history(
        session_id=session_id,
        user_id=user_id,
        limit=10
    )

    search_query = rewrite_query(question, history)
    print("Search query:", search_query)

    start = perf_counter()
    results = retrieve_documents(search_query)
    print(f"Retrieval: {perf_counter() - start:.1f}s")

    if results:
        context = "\n\n".join(
            f"Source: {item['source']}\n{item['text']}"
            for item in results
        )

    else:
        context = "No relevant information found in uploaded documents."

    history_text = "\n".join(
        f"{role}: {message}"
        for role, message in history
    )

    prompt = load_prompt().format(
        context=context,
        history=history_text,
        question=question
    )

    print("Prompt length:", len(prompt))

    start = perf_counter()
    answer = generate_response(prompt)
    print(f"Gemini: {perf_counter() - start:.1f}s")

    save_message("user", question, session_id, user_id)
    save_message("assistant", answer, session_id, user_id)

    return answer


if __name__ == "__main__":

    if initialize():

        print("\nRAG Chatbot Started")
        print("Type 'exit' to stop.\n")

        while True:

            question = input("You: ").strip()

            if question.lower() == "exit":
                break

            if question:

                try:
                    print("\nAssistant:", chat(question), "\n")

                except Exception as e:
                    print(f"\nError: {e}\n")