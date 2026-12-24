
import streamlit as st
from pathlib import Path

from run import initialize, build_knowledge_base, chat
from memory.memory import get_chat_history, clear_memory


# Page configuration
st.set_page_config(
    page_title="RAG Document Chatbot",
    page_icon="📚",
    layout="wide"
)


# Create folders
DOCUMENT_FOLDER = Path("data/documents")
DOCUMENT_FOLDER.mkdir(parents=True, exist_ok=True)


# Initialize application
if "initialized" not in st.session_state:
    st.session_state.initialized = initialize()


# Session state
if "messages" not in st.session_state:
    history = get_chat_history(limit=20)

    st.session_state.messages = [
        {"role": role, "content": message}
        for role, message in history
    ]


# Application title
st.title("Document Q&A Chatbot")

st.caption(
    "Upload your documents and ask questions using Gemini RAG."
)


# Sidebar
with st.sidebar:

    st.header("Document Management")

    uploaded_files = st.file_uploader(
        "Upload documents",
        type=["pdf", "docx", "pptx", "txt"],
        accept_multiple_files=True
    )

    if st.button("Process Documents", use_container_width=True):

        if uploaded_files:

            for uploaded_file in uploaded_files:

                file_path = DOCUMENT_FOLDER / uploaded_file.name

                file_path.write_bytes(uploaded_file.getvalue())

            with st.spinner("Processing documents..."):

                success = build_knowledge_base()

            if success:
                st.success("Documents processed successfully!")

            else:
                st.error("Document processing failed.")

        else:
            st.warning("Upload documents first.")

    st.divider()

    st.subheader("Uploaded Documents")

    files = [
        file.name
        for file in DOCUMENT_FOLDER.iterdir()
        if file.is_file()
    ]

    if files:
        for file in files:
            st.write(f"📄 {file}")
    else:
        st.info("No documents uploaded.")

    st.divider()

    if st.button("Clear Chat", use_container_width=True):

        from memory.memory import clear_memory

        clear_memory()
        st.session_state.messages = []

        st.rerun()


# Display conversation
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# User input
question = st.chat_input("Ask something about your documents...")

if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    # Generate answer
    with st.chat_message("assistant"):

        with st.spinner("Searching documents..."):

            try:
                answer = chat(question)

                st.write(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:

                st.error(f"Error: {error}")
