# LocalRAG-Agent

Local-first Agentic RAG system with web access.

## Architecture Overview
This project uses a modular architecture for a local-first LLM system combining Retrieval-Augmented Generation (RAG), memory management, web search, and an intelligent agent layer. The backend is built with FastAPI, making use of Ollama for the LLM runtime, ChromaDB for vector storage, and PostgreSQL for relational data storage.

## Tech Stack
* **Language:** Python 3.11+
* **Framework:** FastAPI
* **LLM Runtime:** Ollama
* **RAG Framework:** LlamaIndex
* **Databases:** ChromaDB (Vector), PostgreSQL (Relational)
* **Web Search:** duckduckgo-search
* **Dependencies:** requirements.txt

## Setup Instructions

1. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure the environment:**
   Copy `.env.example` to `.env` and adjust the variables as needed.
   Ensure PostgreSQL is running and accessible with the credentials provided in `.env`.

4. **Run Ollama:**
   Make sure you have Ollama installed and running. Pull the required model:
   ```bash
   ollama pull qwen2.5:1.5b
   ```

5. **Start the backend:**
   ```bash
   chmod +x run.sh
   ./run.sh
   ```

## Example API Usage

**Create a session:**
```bash
curl -X POST http://localhost:8000/session/create \
     -H "Content-Type: application/json" \
     -d '{"user_id": "user123"}'
```

**Chat:**
```bash
curl -X POST http://localhost:8000/chat \
     -H "Content-Type: application/json" \
     -d '{"session_id": "your-session-id", "query": "What is the capital of France?"}'
```
