import requests
import re

def scrape_web(url: str) -> str:
    """Download content of any web page in markdown format using Jina reader."""
    jina_url = f"https://r.jina.ai/{url}"
    response = requests.get(jina_url)
    response.raise_for_status()
    return response.text

if __name__ == "__main__":
    url = "https://datatalks.club/"
    content = scrape_web(url)
    # Count occurrences of "data" (case-insensitive for robustness, check if specific case is implied)
    # Problem says "data" so I will search specifically for "data"
    count = len(re.findall(r"data", content, re.IGNORECASE))
    print(f"Occurrences of 'data' on {url}: {count}")
