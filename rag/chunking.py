import re
import textwrap


def split_sentences(text):

    sentences = re.split(r'(?<=[.!?])\s+', text)

    return [sentence.strip() for sentence in sentences if sentence.strip()]


def chunk_text(text, chunk_size=500, overlap=100):

    # Break oversized sentences so every chunk stays within chunk_size
    pieces = []

    for sentence in split_sentences(text):
        pieces.extend(
            textwrap.wrap(
                sentence,
                width=chunk_size - overlap - 1,
                break_on_hyphens=False
            )
        )

    chunks = []
    current_chunk = ""

    for piece in pieces:

        if current_chunk and len(current_chunk) + 1 + len(piece) > chunk_size:

            chunks.append(current_chunk)

            tail = current_chunk[-overlap:] if overlap else ""

            # Don't start the overlap in the middle of a word
            if (len(current_chunk) > len(tail)
                    and current_chunk[-len(tail) - 1] != " "):
                tail = tail.partition(" ")[2]

            current_chunk = tail

        current_chunk = f"{current_chunk} {piece}".strip()

    if current_chunk:
        chunks.append(current_chunk)

    return chunks


def process_documents(documents):

    all_chunks = []

    for document in documents:

        for chunk in chunk_text(document["text"]):

            all_chunks.append({
                "text": chunk,
                "source": document["source"]
            })

    return all_chunks