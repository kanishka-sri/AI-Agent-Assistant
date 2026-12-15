
import os
from dotenv import load_dotenv
from google import genai

from memory import create_memory


# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Create conversation memory
chat = create_memory(client)


# Chat with AI Agent
def run_agent(user_message):

    try:
        response = chat.send_message(user_message)
        return response.text

    except Exception as e:
        return f"Error: {e}"


# Main program
if __name__ == "__main__":

    print("==============================")
    print("      AI AGENT ASSISTANT")
    print("==============================")
    print("Type 'exit' to stop.\n")

    while True:

        question = input("You: ").strip()

        if not question:
            continue

        if question.lower() == "exit":
            print("Goodbye!")
            break

        answer = run_agent(question)

        print("\nAI Agent:", answer)
        print()
