
# RAG Document Q&A Chatbot

Upload documents and ask questions about them in plain language.
The chatbot finds relevant passages with FAISS and answers using Google Gemini.

## Features

- PDF, DOCX, PPTX and TXT support, including Office tables
- Multiple document upload
- Sentence-aware chunking with overlap
- Similarity threshold filtering
- Follow-up question rewriting
- SQLite conversation memory
- Editable prompt file
- Labelled general-knowledge answers when documents lack the information
- Streamlit and terminal interfaces

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python |
| LLM | Google Gemini |
| Embeddings | Sentence Transformers |
| Vector search | FAISS |
| Memory | SQLite |
| Interface | Streamlit |
| Document parsing | PyMuPDF, python-docx, python-pptx |

## How It Works

Documents → Text extraction → Chunks → Embeddings → FAISS index

Question → Embedding → Retrieve chunks → Prompt → Gemini → Answer

## Project Structure

```text
llm/          Gemini setup
rag/          Loading, chunking, embeddings, search
memory/       Chat history
prompts/      Prompt template
tests/        Component check scripts
data/         Documents, index and database (not committed)
app.py        Streamlit app
run.py        Main pipeline and terminal chat
```

## Setup

```bash
git clone https://github.com/kesavan-ds/rag-document-chatbot.git
cd rag-document-chatbot
python -m venv venv
venv\Scripts\activate        # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file:

```text
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=your_gemini_model
EMBEDDING_MODEL=all-MiniLM-L6-v2
```

## Run

```bash
streamlit run app.py
```

## Check Components

These scripts print output for manual checking.

```bash
python -m tests.test_retrieval
```

## Limitations

- Scanned PDFs need OCR, which is not included
- Delete `data/processed` after removing a document or changing chunking
- All users share one document index
- Answers do not yet show source citations
