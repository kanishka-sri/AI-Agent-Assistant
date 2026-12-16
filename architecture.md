

\# AI Agent Assistant – System Architecture



\## 1. Overview



The AI Agent Assistant is a Generative AI application built using Python, Google Gemini, and Streamlit. It combines AI conversations, tool calling, and Retrieval-Augmented Generation (RAG).



\## 2. Architecture Flow



```mermaid

flowchart TD

&#x20;   A\[User] --> B\[Streamlit Interface]



&#x20;   B --> C\[AI Agent Chat]

&#x20;   B --> D\[Chat with PDF]



&#x20;   C --> E\[Gemini LLM]

&#x20;   E --> F\[Tool Calling]

&#x20;   F --> G\[Calculator]

&#x20;   F --> H\[Country Information REST API]



&#x20;   D --> I\[PDF Upload]

&#x20;   I --> J\[Text Extraction]

&#x20;   J --> K\[Text Chunking]

&#x20;   K --> L\[Gemini Embeddings]

&#x20;   L --> M\[Vector Similarity Search]

&#x20;   M --> N\[Relevant Context]

&#x20;   N --> E



&#x20;   C --> O\[SQLite Chat History]

&#x20;   D --> E

```



\## 3. Main Components



\- \*\*Frontend:\*\* Streamlit

\- \*\*LLM:\*\* Google Gemini

\- \*\*Agent Tools:\*\* Calculator and Country Information API

\- \*\*RAG:\*\* PDF extraction, chunking, embeddings, and similarity search

\- \*\*Database:\*\* SQLite

\- \*\*Programming Language:\*\* Python



\## 4. Working Process



1\. The user interacts with the Streamlit interface.

2\. AI Agent Chat sends messages to Gemini.

3\. Gemini can call tools for calculations and country information.

4\. Chat with PDF extracts text and divides it into chunks.

5\. Gemini embeddings represent the document chunks and user question.

6\. Similarity search retrieves relevant chunks.

7\. Gemini generates an answer using the retrieved context.

8\. SQLite stores chat history.
