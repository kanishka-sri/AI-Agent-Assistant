
from tools import (
    add_numbers,
    multiply_numbers,
    subtract_numbers,
    divide_numbers,
    get_country_info
)


def create_memory(client):

    chat = client.chats.create(
        model="gemini-3.5-flash-lite",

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
              such as capital, population, region and currency
              using an external REST API.

            TOOL RULES:
            - Use calculator tools for mathematical calculations.
            - Use get_country_info for country information requests.
            - Do not invent API results.
            - If a tool returns an error, explain it clearly.

            MEMORY:
            Remember information shared earlier in the
            current conversation.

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
