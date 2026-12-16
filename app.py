
import streamlit as st
import uuid

from agent import create_agent_session, run_agent
from database import (
    initialize_database,
    save_chat,
    save_message,
    get_all_chats,
    get_messages,
    delete_chat
)

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Agent Assistant",
    page_icon="🤖",
    layout="wide"
)

# --------------------------------------------------
# DATABASE INITIALIZATION
# --------------------------------------------------

initialize_database()

# --------------------------------------------------
# CUSTOM STYLING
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
# CREATE NEW CHAT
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


# --------------------------------------------------
# LOAD SAVED CHATS
# --------------------------------------------------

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


# --------------------------------------------------
# PENDING PROMPT
# --------------------------------------------------

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("🤖 AI Assistant")

    st.caption("Powered by Google Gemini")

    st.divider()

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

                elif (
                    st.session_state.active_chat == chat_id
                ):

                    st.session_state.active_chat = next(
                        iter(st.session_state.chats)
                    )

                st.rerun()

    st.divider()

    st.caption("Python • Gemini • Streamlit • SQLite")


# --------------------------------------------------
# ACTIVE CHAT VALIDATION
# --------------------------------------------------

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


# --------------------------------------------------
# MAIN INTERFACE
# --------------------------------------------------

st.title("🤖 AI Agent Assistant")

st.caption(
    "Your intelligent assistant for calculations and country information."
)


# --------------------------------------------------
# WELCOME SCREEN
# --------------------------------------------------

if not active_chat["messages"]:

    st.markdown("### 👋 Hello! How can I help you?")

    st.write(
        "Choose an example or type your own question."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        if st.button("🧮 Add 100 and 200"):

            st.session_state.pending_prompt = (
                "Add 100 and 200"
            )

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


# --------------------------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------------------------

for message in active_chat["messages"]:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# --------------------------------------------------
# CHAT INPUT
# --------------------------------------------------

prompt = st.chat_input("Ask me anything...")


if st.session_state.pending_prompt:

    prompt = st.session_state.pending_prompt

    st.session_state.pending_prompt = None


# --------------------------------------------------
# PROCESS USER MESSAGE
# --------------------------------------------------

if prompt:

    # Save user message in session
    active_chat["messages"].append({
        "role": "user",
        "content": prompt
    })

    # Save user message in SQLite
    save_message(
        active_id,
        "user",
        prompt
    )

    # Update chat title
    if active_chat["title"] == "New Chat":

        active_chat["title"] = prompt[:30]

        save_chat(
            active_id,
            active_chat["title"]
        )

    with st.chat_message("user"):

        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = run_agent(
                prompt,
                active_chat["agent"]
            )

            st.markdown(response)

    # Save assistant response
    active_chat["messages"].append({
        "role": "assistant",
        "content": response
    })

    save_message(
        active_id,
        "assistant",
        response
    )

    st.rerun()
