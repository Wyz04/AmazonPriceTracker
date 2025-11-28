import requests
from bs4 import BeautifulSoup

def fetch(url: str) -> str:
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,/;q=0.8",
        "Accept-Language": "es-ES,es;q=0.9,en;q=0.8",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "Referer": "https://www.amazon.es/",
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print(f"Failed to fetch {url}: {e}")
        return None

def extract_price(html):
    if not html:
        return None
    soup = BeautifulSoup(html, "html.parser")
    input_tag = soup.find("input", {"name": "items[0.base][customerVisiblePrice][displayString]"})
    if input_tag and input_tag.has_attr("value"):
        price_string = input_tag["value"]
        price_clean = price_string.replace('€', '').replace(' ', '').replace(',', '.')
        try:
            return float(price_clean)
        except ValueError:
            return None
    return None

def scrape(url: str):
    html = fetch(url)
    if html:
        return extract_price(html)
    return None