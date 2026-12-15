
import streamlit as st
import uuid

from agent import create_agent_session, run_agent


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Agent Assistant",
    page_icon="🤖",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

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


# ==========================================
# SESSION INITIALIZATION
# ==========================================

def create_new_chat():

    chat_id = str(uuid.uuid4())

    st.session_state.chats[chat_id] = {
        "title": "New Chat",
        "messages": [],
        "agent": create_agent_session()
    }

    st.session_state.active_chat = chat_id


if "chats" not in st.session_state:

    st.session_state.chats = {}

    create_new_chat()


if "pending_prompt" not in st.session_state:

    st.session_state.pending_prompt = None


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🤖 AI Assistant")

    st.caption("Powered by Google Gemini")

    st.divider()

    if st.button(
        "＋ New Chat",
        use_container_width=True
    ):

        create_new_chat()
        st.rerun()

    st.divider()

    st.subheader("Recent Chats")

    chat_items = list(st.session_state.chats.items())

    for chat_id, chat in reversed(chat_items):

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

                del st.session_state.chats[chat_id]

                if not st.session_state.chats:

                    create_new_chat()

                elif st.session_state.active_chat == chat_id:

                    st.session_state.active_chat = next(
                        iter(st.session_state.chats)
                    )

                st.rerun()

    st.divider()

    st.caption("AI Agent Assistant")
    st.caption("Python • Gemini • Streamlit")


# ==========================================
# MAIN CHAT INTERFACE
# ==========================================

active_id = st.session_state.active_chat

active_chat = st.session_state.chats[active_id]


st.title("🤖 AI Agent Assistant")

st.caption(
    "Your intelligent assistant for calculations "
    "and country information."
)


# ==========================================
# WELCOME SCREEN
# ==========================================

if not active_chat["messages"]:

    st.markdown("### 👋 Hello! How can I help you?")

    st.write("Choose an example or type your own question.")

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


# ==========================================
# DISPLAY CHAT HISTORY
# ==========================================

for message in active_chat["messages"]:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ==========================================
# CHAT INPUT
# ==========================================

prompt = st.chat_input("Ask me anything...")


if st.session_state.pending_prompt:

    prompt = st.session_state.pending_prompt

    st.session_state.pending_prompt = None


# ==========================================
# PROCESS USER MESSAGE
# ==========================================

if prompt:

    active_chat["messages"].append({
        "role": "user",
        "content": prompt
    })

    if active_chat["title"] == "New Chat":

        active_chat["title"] = prompt[:30]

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

    st.rerun()
