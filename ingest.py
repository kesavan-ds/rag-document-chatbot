import fitz
import os
import re


def extract_pdf_text(pdf_path):

    doc = fitz.open(pdf_path)

    text = ""

    for page in doc:
        text += page.get_text() + "\n"

    doc.close()

    return text



def chunk_text(text, chunk_size=500, overlap=50):

    sentences = re.split(r'(?<=[.!?])\s+', text)

    chunks = []
    current_chunk = ""

    for sentence in sentences:

        if len(current_chunk) + len(sentence) <= chunk_size:

            current_chunk += sentence + " "

        else:

            chunks.append(current_chunk.strip())

            current_chunk = current_chunk[-overlap:] + sentence + " "

    if current_chunk.strip():
        chunks.append(current_chunk.strip())

    return chunks