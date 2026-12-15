
from google.genai import types

from tools import (
    add_numbers,
    multiply_numbers,
    subtract_numbers,
    divide_numbers,
    get_country_info
)


def create_memory(client, previous_messages=None):

    history = []

    if previous_messages:
        for message in previous_messages:
            role = "user" if message["role"] == "user" else "model"

            history.append(
                types.Content(
                    role=role,
                    parts=[types.Part.from_text(text=message["content"])]
                )
            )

    chat = client.chats.create(
        model="gemini-3.5-flash-lite",

        history=history,

        config={
            "system_instruction": """
            You are an intelligent AI Agent Assistant.

            Follow this workflow for every user request:

            1. UNDERSTAND TASK:
               Understand what the user wants.

            2. DECIDE ACTION:
               Decide whether a Python tool is needed.

            3. USE TOOL:
               Select the correct tool when necessary.

            4. PROCESS RESULT:
               Read the tool result and understand it.

            5. RESPOND:
               Give a clear and helpful answer.

            AVAILABLE TOOLS:
            - add_numbers: Add two numbers.
            - subtract_numbers: Subtract one number from another.
            - multiply_numbers: Multiply two numbers.
            - divide_numbers: Divide two numbers.
            - get_country_info: Retrieve country information
              using an external REST API.

            TOOL RULES:
            - Use calculator tools for mathematical calculations.
            - Use get_country_info for country information.
            - Do not invent API results.
            - Explain tool errors clearly.

            MEMORY:
            Remember previous messages in the current conversation.

            SAFETY:
            - Never invent calculation results.
            - Never divide by zero.
            - Ask questions when a request is unclear.
            """,

            "tools": [
                add_numbers,
                multiply_numbers,
                subtract_numbers,
                divide_numbers,
                get_country_info
            ]
        }
    )

    return chat
