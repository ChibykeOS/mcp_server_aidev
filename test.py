import requests

def scrape_web(url: str) -> str:
    """Download content of any web page in markdown format using Jina reader."""
    jina_url = f"https://r.jina.ai/{url}"
    response = requests.get(jina_url)
    response.raise_for_status()
    return response.text

if __name__ == "__main__":
    url = "https://github.com/alexeygrigorev/minsearch"
    content = scrape_web(url)
    print(f"Character count: {len(content)}")
