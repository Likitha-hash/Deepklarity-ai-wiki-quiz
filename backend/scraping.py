import requests
from bs4 import BeautifulSoup

def scrape_wiki(url):
    resp = requests.get(url)
    soup = BeautifulSoup(resp.text, "html.parser")
    # Title extraction
    title_tag = soup.find('h1')
    title = title_tag.text if title_tag else "No Title"
    # Summary extraction (first real paragraph)
    ps = soup.find_all('p')
    summary = ""
    for p in ps:
        if p.text.strip():
            summary = p.text.strip()
            break
    # Sections
    sections = [h.text for h in soup.find_all('span', {'class': 'mw-headline'})]
    # Key entities extraction - for demo, just split by proper nouns
    key_entities = {
        "people": [],
        "organizations": [],
        "locations": []
    }
    html = resp.text
    return title, summary, sections, key_entities, html
