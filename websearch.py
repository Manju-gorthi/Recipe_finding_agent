from typing import Dict, Any
from tavily import TavilyClient
from langchain.tools import tool

client = TavilyClient()

@tool(description="Search the web for a given query and return results.")
def web_search(query: str) -> Dict[str, Any]:
    return client.search(
        query=query,
        search_depth="basic",
        max_results=3
    )
