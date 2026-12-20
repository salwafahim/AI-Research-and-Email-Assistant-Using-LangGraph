import os

import requests
from dotenv import load_dotenv
from langchain_core.tools import tool

load_dotenv()


@tool
def web_search(query: str) -> str:
    """Search the web and return the top results."""
    response = requests.post(
        "https://api.tavily.com/search",
        headers={"Authorization": f"Bearer {os.getenv('TAVILY_API_KEY')}"},
        json={"query": query, "max_results": 3},
        timeout=30,
    )
    response.raise_for_status()
    results = response.json()["results"]
    return "\n\n".join(f"{r['title']}\n{r['url']}\n{r['content']}" for r in results)


if __name__ == "__main__":
    print(web_search.invoke({"query": "What is LangGraph?"}))