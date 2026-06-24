from urllib.parse import quote_plus
import feedparser

def get_news(brand):

    brand = quote_plus(brand)

    url = f"https://news.google.com/rss/search?q={brand}"

    feed = feedparser.parse(url)

    articles = []

    for entry in feed.entries[:20]:

        articles.append({
            "title": entry.title,
            "summary": getattr(entry, "summary", "")
        })

    return articles
