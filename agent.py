
import os
from dotenv import load_dotenv
from google import genai

from memory import create_memory

load_dotenv()


def get_api_key():
    # First, check local environment variables
    api_key = os.getenv("GEMINI_API_KEY")

    # If unavailable, check Streamlit Cloud Secrets
    if not api_key:
        try:
            import streamlit as st
            api_key = st.secrets.get("GEMINI_API_KEY")
        except Exception:
            api_key = None

    if not api_key:
        raise ValueError(
            "Gemini API key not found. "
            "Configure GEMINI_API_KEY in your .env file "
            "or Streamlit Cloud Secrets."
        )

    return api_key


# Initialize Gemini client
API_KEY = get_api_key()
client = genai.Client(api_key=API_KEY)


def create_agent_session(messages=None):
    """Create a Gemini chat session with previous messages."""

    return create_memory(
        client,
        previous_messages=messages
    )


def run_agent(user_message, chat_session):
    """Send a message and return the agent response."""

    try:
        response = chat_session.send_message(user_message)

        return response.text or "No response generated."

    except Exception as error:
        return f"An error occurred: {error}"
