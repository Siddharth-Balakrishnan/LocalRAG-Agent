from sqlalchemy.orm import Session
from backend.agent.router import classify_query
from backend.agent.tools import get_available_tools
from backend.models.ollama_client import generate_response
from backend.memory.history import add_message, get_history

def execute_query(session_id: str, query: str, db: Session) -> str:
    # 1. Add user message to history
    add_message(session_id, "user", query, db)
    
    # 2. Get conversation history
    history = get_history(session_id, db)
    
    # 3. Classify query
    route = classify_query(query)
    
    # 4. Gather context based on route
    context = ""
    if route in ["rag", "web"]:
        tools = get_available_tools()
        tool_func = tools[route]
        context = tool_func(query)
    
    # 5. Build prompt
    prompt = f"System: You are a helpful AI assistant.\n"
    if context:
         prompt += f"Context information:\n{context}\n\n"
         
    # Add recent history (e.g. last 5 messages)
    for msg in history[-5:]:
        role = "User" if msg["role"] == "user" else "Assistant"
        prompt += f"{role}: {msg['content']}\n"
    
    prompt += "Assistant: "
    
    # 6. Generate response from LLM
    response = generate_response(prompt)
    
    # 7. Save assistant response to history
    add_message(session_id, "assistant", response, db)
    
    return response
