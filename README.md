# 🤖 AI Agent Assistant

An intelligent AI assistant built using Python, Google Gemini, Streamlit, and SQLite. It can perform calculations, retrieve country information through an external REST API, and maintain separate chat conversations.

## 🚀 Features

- **Gemini AI Integration** – AI-powered conversational assistant.
- **Tool Calling** – Executes Python functions for calculations.
- **Calculator** – Addition, subtraction, multiplication, and division.
- **Country Information** – Retrieves country details using the countries.dev REST API.
- **Multiple Chat Sessions** – Create, switch between, and delete conversations.
- **SQLite Database** – Stores chat history persistently.
- **Conversation Restoration** – Restores saved conversation messages when reopening chats.
- **Streamlit Interface** – Interactive chat interface.

## 🛠️ Technologies Used

- Python
- Google Gemini API
- Streamlit
- SQLite
- REST API
- Requests
- python-dotenv

## 📁 Project Structure

```text
AI-Agent-Assistant/
├── app.py
├── agent.py
├── memory.py
├── database.py
├── tools.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## ⚙️ Installation

1. Clone the repository:

```bash
git https://github.com/kanishka-sri/AI-Agent-Assistant.git
```

2. Open the project folder:

```bash
cd AI-Agent-Assistant
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## 🔑 API Configuration

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key.

Never upload your `.env` file to GitHub.

## ▶️ Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🧮 Available Tools

| Tool | Function |
|---|---|
| add_numbers | Addition |
| subtract_numbers | Subtraction |
| multiply_numbers | Multiplication |
| divide_numbers | Division |
| get_country_info | Country information |

## 💾 Database

SQLite stores conversation titles and messages in `chat_history.db`. The database is created automatically when the application starts.

## 🎯 Project Objective

To demonstrate how AI agents can interact with external APIs, execute Python tools, manage conversational sessions, and store conversation history using a database.

## 👩‍💻 Developer

Developed as a Generative AI project using Python and Google Gemini.