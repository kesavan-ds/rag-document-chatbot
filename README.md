
# RAG Document Q&A Chatbot

## Project Overview

Built a Retrieval-Augmented Generation (RAG)
chatbot that allows users to upload multiple
documents and ask questions using natural language.

The system retrieves relevant document information
using FAISS and generates answers using Google Gemini.

## Features

- Multiple document upload
- PDF, DOCX, PPTX and TXT support
- Sentence-aware text chunking
- Sentence Transformers embeddings
- FAISS vector similarity search
- Similarity threshold filtering
- Gemini-powered answer generation
- SQLite conversation memory
- Customizable prompts
- Streamlit frontend
- Multi-folder document indexing

## Technologies Used

| Component | Technology |
|---|---|
| Programming | Python |
| LLM | Google Gemini |
| Embeddings | Sentence Transformers |
| Vector Search | FAISS |
| Database | SQLite |
| Frontend | Streamlit |
| PDF Processing | PyMuPDF |
| DOCX Processing | python-docx |
| PPTX Processing | python-pptx |

## Project Structure

rag_chatbot/
- llm/              # Gemini configuration
- rag/              # RAG pipeline
- memory/           # Conversation memory
- prompts/          # Custom prompts
- data/documents/   # Uploaded documents
- data/processed/   # FAISS index and metadata
- app.py            # Streamlit frontend
- run.py            # Main application
- test.py           # Testing
- README.md         # Documentation
- requirements.txt  # Dependencies

## Installation

### 1. Clone the repository

git clone https://github.com/kesavan-ds/rag-document-chatbot.git

### 2. Navigate to the project

cd rag_chatbot

### 3. Install dependencies

pip install -r requirements.txt

### 4. Configure environment variables

Create a .env file.

GEMINI_API_KEY=your_api_key
GEMINI_MODEL=your_supported_gemini_model
EMBEDDING_MODEL=all-MiniLM-L6-v2

### 5. Run the application

streamlit run app.py

## How It Works

1. User uploads documents.
2. Text is extracted from documents.
3. Documents are divided into smaller chunks.
4. Sentence Transformers converts chunks into embeddings.
5. FAISS stores the embeddings.
6. User submits a question.
7. The question is converted into an embedding.
8. FAISS retrieves relevant document chunks.
9. Similarity threshold filters irrelevant results.
10. Gemini generates an answer using retrieved context.
11. SQLite stores conversation history.

## Testing

Run:

python test.py

## Future Improvements

- Better document update and deletion support
- OCR support for scanned PDFs
- Multiple conversation sessions
- Improved retrieval evaluation
- Source citations in chatbot responses
