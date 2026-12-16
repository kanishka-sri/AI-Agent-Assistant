
import streamlit as st
import uuid
import hashlib
import io
import os

from dotenv import load_dotenv
from google import genai

from agent import create_agent_session, run_agent
from database import (
    initialize_database,
    save_chat,
    save_message,
    get_all_chats,
    get_messages,
    delete_chat
)

from rag_engine import (
    extract_pdf_text,
    create_document_index,
    retrieve_chunks,
    answer_from_context
)

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Agent Assistant",
    page_icon="🤖",
    layout="wide"
)

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    st.error("Gemini API key not found. Check your .env file.")
    st.stop()

client = genai.Client(api_key=API_KEY)

initialize_database()

# --------------------------------------------------
# STYLING
# --------------------------------------------------

st.markdown("""
<style>
.main {
    background-color: #0e1117;
}
.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}
[data-testid="stSidebar"] {
    background-color: #151923;
}
.stChatMessage {
    border-radius: 12px;
}
.stButton button {
    border-radius: 10px;
    width: 100%;
    font-weight: 500;
}
h1 {
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# AI AGENT CHAT FUNCTIONS
# --------------------------------------------------

def create_new_chat():

    chat_id = str(uuid.uuid4())

    st.session_state.chats[chat_id] = {
        "title": "New Chat",
        "messages": [],
        "agent": create_agent_session()
    }

    save_chat(chat_id, "New Chat")

    st.session_state.active_chat = chat_id


if "chats" not in st.session_state:

    st.session_state.chats = {}

    saved_chats = get_all_chats()

    for chat_id, title in saved_chats:

        messages = [
            {
                "role": role,
                "content": content
            }
            for role, content in get_messages(chat_id)
        ]

        st.session_state.chats[chat_id] = {
            "title": title,
            "messages": messages,
            "agent": create_agent_session(messages)
        }

    if st.session_state.chats:

        st.session_state.active_chat = next(
            iter(st.session_state.chats)
        )

    else:
        create_new_chat()


if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("🤖 AI Assistant")

    st.caption("Powered by Google Gemini")

    st.divider()

    mode = st.radio(
        "Choose Assistant Mode",
        [
            "AI Agent Chat",
            "Chat with PDF"
        ]
    )

    st.divider()

    if mode == "AI Agent Chat":

        if st.button("＋ New Chat", use_container_width=True):

            create_new_chat()
            st.rerun()

        st.divider()

        st.subheader("Recent Chats")

        for chat_id, chat in reversed(
            list(st.session_state.chats.items())
        ):

            col1, col2 = st.columns([5, 1])

            with col1:

                if st.button(
                    chat["title"],
                    key=f"chat_{chat_id}",
                    use_container_width=True
                ):

                    st.session_state.active_chat = chat_id
                    st.rerun()

            with col2:

                if st.button(
                    "🗑️",
                    key=f"delete_{chat_id}"
                ):

                    delete_chat(chat_id)

                    del st.session_state.chats[chat_id]

                    if not st.session_state.chats:
                        create_new_chat()

                    elif st.session_state.active_chat == chat_id:
                        st.session_state.active_chat = next(
                            iter(st.session_state.chats)
                        )

                    st.rerun()

    st.divider()

    st.caption("Python • Gemini • RAG • SQLite")


# --------------------------------------------------
# AI AGENT CHAT MODE
# --------------------------------------------------

if mode == "AI Agent Chat":

    if (
        "active_chat" not in st.session_state
        or st.session_state.active_chat not in st.session_state.chats
    ):

        if st.session_state.chats:
            st.session_state.active_chat = next(
                iter(st.session_state.chats)
            )
        else:
            create_new_chat()

    active_id = st.session_state.active_chat
    active_chat = st.session_state.chats[active_id]

    st.title("🤖 AI Agent Assistant")

    st.caption(
        "Your intelligent assistant for calculations and country information."
    )

    if not active_chat["messages"]:

        st.markdown("### 👋 Hello! How can I help you?")

        st.write(
            "Choose an example or type your own question."
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("🧮 Add 100 and 200"):
                st.session_state.pending_prompt = "Add 100 and 200"
                st.rerun()

        with col2:
            if st.button("🌍 Capital of Japan"):
                st.session_state.pending_prompt = (
                    "What is the capital of Japan?"
                )
                st.rerun()

        with col3:
            if st.button("✖️ Multiply 25 by 8"):
                st.session_state.pending_prompt = (
                    "Multiply 25 by 8"
                )
                st.rerun()

    for message in active_chat["messages"]:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input("Ask me anything...")

    if st.session_state.pending_prompt:

        prompt = st.session_state.pending_prompt
        st.session_state.pending_prompt = None

    if prompt:

        active_chat["messages"].append({
            "role": "user",
            "content": prompt
        })

        save_message(active_id, "user", prompt)

        if active_chat["title"] == "New Chat":

            active_chat["title"] = prompt[:30]

            save_chat(active_id, active_chat["title"])

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                response = run_agent(
                    prompt,
                    active_chat["agent"]
                )

                st.markdown(response)

        active_chat["messages"].append({
            "role": "assistant",
            "content": response
        })

        save_message(active_id, "assistant", response)

        st.rerun()


# --------------------------------------------------
# CHAT WITH PDF MODE (RAG)
# --------------------------------------------------

elif mode == "Chat with PDF":

    st.title("📄 Chat With Your Documents")

    st.caption(
        "Upload a PDF and ask questions based on its content."
    )

    st.sidebar.subheader("RAG Settings")

    chunk_size = st.sidebar.slider(
        "Chunk size",
        200, 1200, 500, 50,
        key="rag_chunk_size"
    )

    overlap = st.sidebar.slider(
        "Chunk overlap",
        0, 300, 100, 20,
        key="rag_overlap"
    )

    top_k = st.sidebar.slider(
        "Chunks to retrieve",
        1, 5, 3,
        key="rag_top_k"
    )

    min_score = st.sidebar.slider(
        "Minimum match score",
        0.0, 1.0, 0.5, 0.05,
        key="rag_min_score"
    )

    uploaded_file = st.file_uploader(
        "Upload your PDF document",
        type=["pdf"],
        key="rag_pdf_upload"
    )

    if uploaded_file:

        pdf_bytes = uploaded_file.getvalue()

        file_hash = hashlib.sha256(pdf_bytes).hexdigest()

        document_key = (
            file_hash,
            chunk_size,
            overlap
        )

        if st.session_state.get("rag_document_key") != document_key:

            with st.spinner("Reading and indexing your PDF..."):

                try:

                    pdf_file = io.BytesIO(pdf_bytes)

                    document_text = extract_pdf_text(pdf_file)

                    chunks, vectors = create_document_index(
                        client,
                        document_text,
                        chunk_size,
                        overlap
                    )

                    st.session_state.rag_chunks = chunks
                    st.session_state.rag_vectors = vectors
                    st.session_state.rag_document_key = document_key
                    st.session_state.rag_messages = []

                except Exception as e:

                    st.error(f"Could not process PDF: {e}")
                    st.stop()

        st.success(
            f"Successfully indexed {len(st.session_state.rag_chunks)} text chunks."
        )

        if "rag_messages" not in st.session_state:
            st.session_state.rag_messages = []

        for message in st.session_state.rag_messages:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        question = st.chat_input(
            "Ask a question about your PDF..."
        )

        if question:

            st.session_state.rag_messages.append({
                "role": "user",
                "content": question
            })

            with st.chat_message("user"):
                st.markdown(question)

            with st.chat_message("assistant"):

                with st.spinner("Searching your document..."):

                    try:

                        results = retrieve_chunks(
                            client,
                            question,
                            st.session_state.rag_chunks,
                            st.session_state.rag_vectors,
                            top_k
                        )

                        found = [
                            (score, chunk)
                            for score, chunk in results
                            if score >= min_score
                        ]

                        if found:

                            reply = answer_from_context(
                                client,
                                question,
                                found
                            )

                        else:

                            reply = (
                                "I don't know. Nothing relevant "
                                "was found in the document."
                            )

                        st.markdown(reply)

                        with st.expander("View retrieved sources"):

                            for score, chunk in results:

                                status = (
                                    "Used"
                                    if score >= min_score
                                    else "Below threshold"
                                )

                                st.write(
                                    f"**Score: {score:.2f} — {status}**"
                                )

                                st.write(chunk)

                    except Exception as e:

                        reply = f"Error: {e}"
                        st.error(reply)

            st.session_state.rag_messages.append({
                "role": "assistant",
                "content": reply
            })

            st.rerun()

    else:

        st.info(
            "Upload a PDF to start asking questions about your document."
        )
