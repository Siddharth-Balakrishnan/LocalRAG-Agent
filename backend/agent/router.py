def classify_query(query: str) -> str:
    query_lower = query.lower()
    # Simple rule-based classification
    if "search" in query_lower or "news" in query_lower or "current" in query_lower or "latest" in query_lower:
        return "web"
    elif "db" in query_lower or "document" in query_lower:
        return "rag"
    else:
        return "direct" # direct LLM answer
