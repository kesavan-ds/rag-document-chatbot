
import re


def split_sentences(text):

    sentences = re.split(r'(?<=[.!?])\s+', text)

    return [sentence.strip() for sentence in sentences if sentence.strip()]


def chunk_text(text, chunk_size=500, overlap=100):

    sentences = split_sentences(text)

    chunks = []
    current_chunk = ""
    
    for sentence in sentences:

        if len(current_chunk) + len(sentence) <= chunk_size:

            current_chunk += " " + sentence

        else:

            if current_chunk:
                chunks.append(current_chunk.strip())

            current_chunk = current_chunk[-overlap:] + " " + sentence

    if current_chunk.strip():
        chunks.append(current_chunk.strip())

    return chunks


def process_documents(documents):

    all_chunks = []

    for document in documents:

        chunks = chunk_text(document["text"])

        for chunk in chunks:

            all_chunks.append({
                "text": chunk,
                "source": document["source"]
            })

    return all_chunks
