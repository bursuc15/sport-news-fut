import requests
from bs4 import BeautifulSoup
import json

URL = "https://www.digisport.ro/fotbal"
HEADERS = {"User-Agent": "Mozilla/5.0"}

def get_news():
    r = requests.get(URL, headers=HEADERS)
    soup = BeautifulSoup(r.text, "html.parser")
    
    news_list = []
    articles = soup.select("article.article-item")[:20]
    
    for art in articles:
        title = art.select_one("h2.title a")
        if title:
            news_list.append({
                "title": title.text.strip(),
                "link": title['href'] if title['href'].startswith('http') else "https://www.digisport.ro" + title['href']
            })
    return news_list

if __name__ == "__main__":
    news = get_news()
    with open("news.json", "w", encoding="utf-8") as f:
        json.dump(news, f, ensure_ascii=False, indent=2)
    print(f"Salvat {len(news)} stiri in news.json")
