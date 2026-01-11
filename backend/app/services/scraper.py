import requests
from bs4 import BeautifulSoup

def scrape_wikipedia(url: str) -> dict:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.find("h1").text

    paragraphs = soup.select("p")
    content = " ".join(p.text for p in paragraphs if len(p.text) > 50)

    sections = [h.text for h in soup.select("h2 span.mw-headline")]

    return {
        "url": url,
        "title": title,
        "content": content[:6000],
        "sections": sections[:10]
    }
