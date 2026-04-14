import requests
from backend.utils.config import OLLAMA_BASE_URL, MODEL_NAME

def generate_response(messages: list) -> str:
    """
    Sends a chat completion request to Ollama using the /api/chat endpoint.
    Expects messages in format: [{"role": "system"/"user"/"assistant", "content": "..."}]
    """
    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False
    }
    try:
        print(f"[LLM] Calling Ollama with {len(messages)} messages...")
        response = requests.post(f"{OLLAMA_BASE_URL}/api/chat", json=payload)
        response.raise_for_status()
        res_data = response.json()
        
        reply = res_data.get("message", {}).get("content", "")
        return reply
    except Exception as e:
        print(f"Error calling Ollama: {e}")
        return "Error communicating with LLM."
