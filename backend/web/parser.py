def format_search_results(results: list) -> str:
    if not results:
        return "No results found."
    formatted = "Web Search Results:\n"
    for r in results:
        formatted += f"- {r.get('title')}: {r.get('body')} ({r.get('href')})\n"
    return formatted
