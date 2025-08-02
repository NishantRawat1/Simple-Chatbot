# Simple‑Chatbot 🤖

**A Retrieval‑Augmented (RAG) Q&A chatbot built with LangChain, HuggingFace & OpenAI.**

This command-line chatbot:
- **Loads your own CSV dataset**, chunks it into text snippets,
- **Indexes embeddings using Chroma**,
- **Retrieves relevant context** when you ask a question,
- And then **uses a GPT‑based LLM** (e.g. GPT‑4o‑mini via OpenAI) to generate intelligent answers.

---

## 🚀 Features

- **Easy to configure**: define custom prompts and parameters.
- **Runs locally** without needing Docker or external vector stores.
- **Fallback to general-purpose LLM**—responds even if your dataset doesn't include the specific answer.
- **Interactive mode**: ask multiple questions in a session until you type `exit`.
- **Security by design**: API key never stored in code; use `.env` instead.

---

## 📂 Directory Structure
├── Assignment 8.py # Main chatbot script
├── Training Dataset.csv # Your custom CSV knowledge base
├── chroma_db/ # Chroma’s persistent DB folder
├── LICENSE # MIT license
├── README.md # (this file)
└── key.env # Sample .env file template (not tracked)

---

## ⚙️ Prerequisites & Installation

1. Clone this repository:

    ```bash
    git clone https://github.com/NishantRawat1/Simple-Chatbot.git
    cd Simple-Chatbot
    ```

2. Create a virtual environment and activate it:

    ```bash
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1   # (PowerShell)
    ```

3. Install dependencies:

    ```bash
    pip install langchain langchain-openai langchain-huggingface langchain-community chromadb sentence-transformers pandas python-dotenv
    ```

4. Create `.env` (or `key.env`) in the project root:

    ```ini
    OPENAI_API_KEY=sk-********************************
    ```

   **Never commit** this file to Git. Check `.gitignore` to confirm it’s ignored.

---

## 🧪 Usage

### Run the interactive chatbot:

```bash
python Assignment\ 8.py


You'll see:
🔍 Ask me anything (type 'exit' to quit):
❓ You:
Just type your question and hit Enter.

Example:
❓ You: What are the criteria for loan approval?
🤖 Answer:
Approval depends on factors such as income, credit history, location (urban, semi‑urban, rural), …



