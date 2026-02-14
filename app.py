import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv(override=True)

from ddgs import DDGS

def search_web(query: str):
    """Search DuckDuckGo and return results"""
    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=3)
        return list(results)

# Test it
if __name__ == "__main__":
    print("Starting web search test...")
    try:
        results = search_web("python asyncio tutorial")
        print(f"Got {len(results)} results")
        for i, r in enumerate(results, 1):
            print(f"{i}. {r['title']}")
            print(f"   {r['href']}")
            print(f"   {r['body'][:100]}...")
            print()
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()