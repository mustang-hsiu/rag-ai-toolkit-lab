import requests

def search_internet(query: str):
    """Searches the internet for real-time data."""
    print(f"Executing web search: {query}")
    # mock return
    return f"Search result for {query}: The capital of France is Paris."

def calculator(expr: str):
    """Evaluates mathematical expressions."""
    print(f"Computing: {expr}")
    return eval(expr)
