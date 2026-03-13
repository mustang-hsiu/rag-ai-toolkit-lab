import requests
from bs4 import BeautifulSoup

def fetch_content(url):
    """Simple requests-based scraper."""
    print(f"Fetching: {url}")
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        resp = requests.get(url, headers=headers)
        if resp.status_code == 200:
            soup = BeautifulSoup(resp.content, "lxml")
            return soup.get_text()[:1000] # Grab first 1k chars
    except Exception as e:
        print(f"Error: {e}")
    return None

if __name__ == "__main__":
    # content = fetch_content("https://news.ycombinator.com")
    # print(content)
    print("Scraper Logic Ready.")
