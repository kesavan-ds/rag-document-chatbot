
import streamlit as st
import uuid
from pathlib import Path

from run import initialize, build_knowledge_base, chat
from memory.memory import get_chat_history, clear_memory


st.set_page_config(
    page_title="RAG Chatbot",
    page_icon="💬"
)

# Styling
st.markdown("""
<style>
.stApp {background: #212121; color: white;}
section[data-testid="stSidebar"] {background: #171717;}
.block-container {max-width: 850px; padding-bottom: 100px;}
</style>
""", unsafe_allow_html=True)


# Initialize
if "initialized" not in st.session_state:
    from memory.memory import create_memory_table

    create_memory_table()
    st.session_state.initialized = True

if "user_id" not in st.session_state:
    st.session_state.user_id = "user_1"

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = get_chat_history(
        session_id=st.session_state.session_id,
        user_id=st.session_state.user_id
    )


# Sidebar
with st.sidebar:

    st.title("💬 RAG Chatbot")

    if st.button("+ New chat", use_container_width=True):

        st.session_state.session_id = str(uuid.uuid4())
        st.session_state.messages = []

        st.rerun()

    st.divider()

    st.subheader("Documents")

    files = st.file_uploader(
        "Upload documents",
        type=["pdf", "docx", "pptx", "txt"],
        accept_multiple_files=True
    )

    if st.button("Process documents"):

        if files:
            folder = Path("data/documents")
            folder.mkdir(parents=True, exist_ok=True)

            for file in files:
                (folder / file.name).write_bytes(file.getvalue())

            with st.spinner("Processing documents..."):
                success = build_knowledge_base()

            if success:
                st.success("Documents processed!")
            else:
                st.error("Processing failed.")

        else:
            st.warning("Upload documents first.")

    st.divider()

    if st.button("Clear current chat"):
        clear_memory(
            session_id=st.session_state.session_id,
            user_id=st.session_state.user_id
        )
        st.session_state.messages = []
        st.rerun()


# Main area
if not st.session_state.messages:

    st.markdown(
        "<h2 style='text-align:center; margin-top:150px;'>"
        "What can I help you with?</h2>",
        unsafe_allow_html=True
    )

else:

    for role, message in st.session_state.messages:

        with st.chat_message(role):
            st.markdown(message)


# Chat input
question = st.chat_input("Ask anything about your documents...")

if question:

    with st.chat_message("user"):
        st.markdown(question)

    st.session_state.messages.append(("user", question))

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                answer = chat(
                    question,
                    session_id=st.session_state.session_id,
                    user_id=st.session_state.user_id
                )

                st.markdown(answer)

                st.session_state.messages.append(
                    ("assistant", answer)
                )

            except Exception as e:
                st.error(str(e))
