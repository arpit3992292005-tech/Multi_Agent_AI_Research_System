import os
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from groq import Groq
from langchain_core.tools import tool
from rich import print

load_dotenv()

# Initialize Groq client using your GROQ_API_KEY
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))



@tool
def web_search(query: str) -> str:
    """Search the web for recent and reliable information on a topic using Groq. Returns synthesized search results and source URLs."""
    try:
        # compound-beta is Groq's built-in model with live web search capabilities
        completion = groq_client.chat.completions.create(
            model="compound-beta",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a web research assistant. Search the web for the user's query "
                        "and return the top findings along with their exact source URLs so a "
                        "scraper tool can read them."
                    ),
                },
                {"role": "user", "content": query},
            ],
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"Search failed: {str(e)}"


@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given URL using Beautiful Soup for deeper reading."""
    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        }
        resp = requests.get(url, timeout=10, headers=headers)
        resp.raise_for_status()

        soup = BeautifulSoup(resp.text, "lxml")

        # Remove noisy tags before extracting text
        for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
            tag.decompose()

        text = soup.get_text(separator="\n", strip=True)

        # Collapse blank lines and cap length so you don't blow up Groq/Mistral context limits
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        clean_text = "\n".join(lines)

        return clean_text[:300]  # Return first 300 characters
    except Exception as e:
        return f"Failed to scrape {url}: {str(e)}"