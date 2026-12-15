
import os
from dotenv import load_dotenv
from google import genai

from memory import create_memory

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)


def create_agent_session(previous_messages=None):
    """Create an agent session with optional previous conversation history."""
    return create_memory(client, previous_messages)


def run_agent(user_message, chat_session=None):
    """Process a user message using the selected chat session."""
    try:
        active_chat = chat_session or create_agent_session()

        response = active_chat.send_message(user_message)

        return response.text

    except Exception as e:
        return f"Error: {e}"


if __name__ == "__main__":
    print("==============================")
    print("      AI AGENT ASSISTANT")
    print("==============================")
    print("Type 'exit' to stop.\n")

    chat = create_agent_session()

    while True:
        question = input("You: ").strip()

        if not question:
            continue

        if question.lower() == "exit":
            print("Goodbye!")
            break

        answer = run_agent(question, chat)

        print("\nAI Agent:", answer)
        print()
