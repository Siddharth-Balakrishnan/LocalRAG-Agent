from sqlalchemy.orm import Session
from backend.agent.router import classify_query
from backend.agent.tools import get_available_tools
from backend.models.ollama_client import generate_response
from backend.memory.history import add_message, get_history

def execute_query(session_id: str, query: str, db: Session) -> str:
    # 1. Add user message to history
    add_message(session_id, "user", query, db)
    
    # 2. Get past history
    history = get_history(session_id, db)
    
    # 3. Classify query & Gather Context
    route = classify_query(query)
    context = ""
    
    if route in ["rag", "web"]:
        tools = get_available_tools()
        tool_func = tools[route]
        context = tool_func(query)
    
    # 4. Construct messages for Chat API
    messages = []
    
    # System context
    sys_content = "You are a helpful AI assistant."
    if context:
        sys_content += f"\nAnswer using the provided context only:\n{context}"
        
    messages.append({"role": "system", "content": sys_content})
    
    # Add history + latest question
    for msg in history[-5:]: # limit to last 5 interactions to prevent context overflow
        messages.append({"role": msg["role"], "content": msg["content"]})
        
    # 5. Generate response from LLM
    response = generate_response(messages)
    
    # 6. Save assistant response to history
    add_message(session_id, "assistant", response, db)
    
    return response
