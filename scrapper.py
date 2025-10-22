# scraper.py
import requests
from bs4 import BeautifulSoup
from langchain.document_loaders import Document
from urllib.parse import urljoin

def scrape_website(url, max_pages=5):
    """
    Scrapes visible text from the given website.
    Returns a list of LangChain Document objects.
    """
    visited = set()
    documents = []

    def crawl(link, depth):
        if link in visited or depth >= max_pages:
            return
        try:
            response = requests.get(link, timeout=5)
            soup = BeautifulSoup(response.text, "html.parser")
            text = soup.get_text(separator="\n", strip=True)
            documents.append(Document(page_content=text, metadata={"source": link}))
            visited.add(link)

            # Crawl internal links
            for a in soup.find_all("a", href=True):
                href = a["href"]
                next_url = urljoin(link, href)
                if next_url.startswith(url):
                    crawl(next_url, depth + 1)
        except Exception as e:
            print(f"[ERROR] Failed to crawl {link}: {e}")

    crawl(url, 0)
    return documents
