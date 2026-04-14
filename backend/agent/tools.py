from backend.rag.retriever import query_rag
from backend.web.search import search_web
from backend.web.parser import format_search_results

def run_rag_tool(query: str) -> str:
    return query_rag(query)

def run_web_tool(query: str) -> str:
    results = search_web(query)
    return format_search_results(results)

def get_available_tools():
    return {
        "rag": run_rag_tool,
        "web": run_web_tool,
        "memory": lambda q: "Memory fetch is directly handled by the executor context."
    }
