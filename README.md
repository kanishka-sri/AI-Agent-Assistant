# AI Agent Assistant

An intelligent AI Agent built with Python and Google's Gemini API. The assistant understands user requests, selects appropriate Python tools, retrieves external country information through a REST API, and maintains conversation context during the current session.

## Project Overview

The AI Agent Assistant demonstrates how Large Language Models (LLMs) can interact with external Python functions and APIs to perform tasks beyond ordinary text generation.

Instead of simply generating answers, the agent can select and execute tools based on the user's request.

## Features

- **AI-powered conversations:** Uses Google Gemini to understand and respond to user requests.
- **Function calling:** Automatically selects appropriate Python functions.
- **Calculator tools:** Supports addition, subtraction, multiplication and division.
- **External API integration:** Retrieves country information using the countries.dev REST API.
- **Conversation memory:** Maintains context throughout the current chat session.
- **Error handling:** Handles division by zero, API errors and unknown country requests.
- **Tool execution logging:** Displays which Python function is executed in the terminal.

## Project Architecture

```mermaid
flowchart TD
    A[User Input] --> B[Agent.py]
    B --> C[Gemini AI]
    C --> D{Select Tool}
    D --> E[Calculator Functions]
    D --> F[Country Information Tool]
    E --> G[Process Result]
    F --> H[Countries.dev REST API]
    H --> G
    G --> I[Gemini Response]
    I --> J[User]
```

## Available Tools

| Tool | Description |
|---|---|
| `add_numbers()` | Adds two numbers |
| `subtract_numbers()` | Subtracts two numbers |
| `multiply_numbers()` | Multiplies two numbers |
| `divide_numbers()` | Divides two numbers with zero protection |
| `get_country_info()` | Retrieves country information from an external API |

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- REST API
- Requests
- Python-dotenv
- JSON

## Project Structure

```text
AI-Agent-Assistant/
│
├── agent.py
├── memory.py
├── tools.py
├── app.py
├── requirements.txt
├── README.md
└── .env
```

**File descriptions:**

- `agent.py` – Main application and user interaction loop.
- `memory.py` – Creates the Gemini chat session and registers available tools.
- `tools.py` – Contains calculator functions and external API integration.
- `.env` – Stores the Gemini API key.
- `requirements.txt` – Lists project dependencies.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/kanishka-sri/AI-Agent-Assistant.git
cd AI-Agent-Assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key. Never upload your actual API key to GitHub.

### 5. Run the application

```bash
python agent.py
```

Type `exit` to stop the assistant.

## Example Execution

**Example 1: External API**

```text
You: What is the capital of Brazil?

[TOOL CALLED] get_country_info

AI Agent: The capital of Brazil is Brasília.
```

**Example 2: Calculator**

```text
You: Multiply 999 by 888.

[TOOL CALLED] multiply_numbers

AI Agent: 999 multiplied by 888 is 887,112.
```

**Example 3: Error Handling**

```text
You: Divide 100 by zero.

AI Agent: Division by zero is not allowed.
```

**Example 4: Unknown Country**

```text
You: Get information about a country named XYZABC.

[TOOL CALLED] get_country_info

AI Agent: Country 'XYZABC' was not found.
```

## Testing

The following functionality has been tested:

- Addition, subtraction, multiplication and division.
- Division-by-zero protection.
- Country information retrieval.
- Unknown country handling.
- Gemini function calling and Python tool execution.
- Conversation context during the active session.

## Future Improvements

- Persistent memory using a database.
- Additional external API integrations.
- More intelligent task planning.
- Web-based user interface.
- Support for additional automation tools.

## Learning Outcomes

Through this project, I explored:

- AI agents and their differences from basic chatbots.
- LLM function calling.
- Connecting Python functions to an LLM.
- External REST API integration.
- Session-based conversation memory.
- Error handling and tool execution.

## Author

**Kanishka Sri D**

Computer Science and Engineering Student

GitHub: [kanishka-sri](https://github.com/kanishka-sri)

---

Built as a hands-on project to explore AI Agent development, tool integration and automation.