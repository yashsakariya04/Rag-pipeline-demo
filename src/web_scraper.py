import requests
from bs4 import BeautifulSoup
from langchain_core.documents import Document


def scrape_url(url: str) -> list[Document]:
    """
    Scrape text content from a URL and return as LangChain Documents.
    Each paragraph/heading is stored as a separate Document.
    """
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    documents = []

    for tag in soup.find_all(["h1", "h2", "h3", "p", "li"]):
        text = tag.get_text(strip=True)
        if text:
            documents.append(Document(page_content=text, metadata={"source": url, "tag": tag.name}))

    print(f"[INFO] Scraped {len(documents)} chunks from {url}")
    return documents
