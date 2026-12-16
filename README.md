
# 🤖 AI Agent Assistant

An intelligent Generative AI application built using Python, Google Gemini, and Streamlit. It combines AI-powered conversations, tool calling, and Retrieval-Augmented Generation (RAG) to answer questions using uploaded PDF documents.

## 🚀 Features

### 1. AI Agent Chat
- AI-powered conversations using Google Gemini.
- Multiple independent chat sessions.
- Persistent conversation history using SQLite.

### 2. Tool Calling
- Addition, subtraction, multiplication, and division.
- Country information retrieval through an external REST API.
- Gemini selects tools based on the user's request.

### 3. Chat with PDF (RAG)
- Upload PDF documents.
- Extract text from uploaded documents.
- Split documents into configurable text chunks.
- Generate embeddings using Gemini.
- Retrieve relevant chunks using cosine similarity.
- Generate answers grounded in retrieved document context.
- Display retrieved source chunks and similarity scores.

## 🛠️ Technologies Used

- Python
- Google Gemini API
- Gemini Embeddings
- Streamlit
- SQLite
- NumPy
- PyPDF
- Requests
- python-dotenv

## 📂 Project Structure

```text
AI-Agent-Assistant/
├── app.py
├── agent.py
├── memory.py
├── database.py
├── tools.py
├── rag_engine.py
├── requirements.txt
├── architecture.md
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/kanishka-sri/AI-Agent-Assistant.git
```

### 2. Navigate to the project

```bash
cd AI-Agent-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment (Windows)

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 🔑 API Configuration

Create a `.env` file in the project directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your API key from Google AI Studio.

Never upload your actual `.env` file or API key to GitHub.

## ▶️ Run the Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

## 🧮 Available Agent Tools

| Tool | Description |
|---|---|
| add_numbers | Addition |
| subtract_numbers | Subtraction |
| multiply_numbers | Multiplication |
| divide_numbers | Division |
| get_country_info | Retrieves country information |

## 📚 RAG Workflow

1. Upload a PDF document.
2. Extract text from the PDF.
3. Divide the extracted text into chunks.
4. Generate embeddings for the chunks.
5. Convert the user's question into an embedding.
6. Retrieve relevant chunks using cosine similarity.
7. Generate an answer using the retrieved context.

## 🏗️ Architecture

See [architecture.md](architecture.md) for the system architecture and workflow diagram.

## 🎯 Project Objective

To demonstrate the integration of Generative AI, AI agents, external tools, REST APIs, and Retrieval-Augmented Generation in a single interactive application.

## 👩‍💻 Developer

Developed as a Generative AI learning and application project using Python and Google Gemini.
