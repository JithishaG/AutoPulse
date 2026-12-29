
import feedparser
from datetime import datetime, timezone


RSS_FEEDS = {
    "Electrek": "https://electrek.co/feed/",
    "Green Car Reports": "https://www.greencarreports.com/rss",
    "InsideEVs": "https://insideevs.com/rss/news/all/",
    "Automotive News": "https://www.autonews.com/arc/outboundfeeds/rss/",
    "CleanTechnica": "https://cleantechnica.com/feed/"
}


def is_relevant(article):

    keywords = [
        "electric vehicle",
        "electric car",
        "EV",
        "battery",
        "automotive",
        "automobile",
        "car",
        "vehicle",
        "hybrid",
        "charging",
        "Tesla",
        "BYD",
        "Toyota",
        "Nissan",
        "autonomous"
    ]

    text = (
        article["title"] + " " + article["summary"]
    ).lower()

    return any(keyword.lower() in text for keyword in keywords)

def collect_news():

    all_articles = []
    seen_links = set()

    for source, url in RSS_FEEDS.items():

        print(f"Fetching news from {source}...")

        try:
            feed = feedparser.parse(url)

            for entry in feed.entries[:10]:
                link = entry.get("link", "")

                if not link or link in seen_links:
                    continue

                seen_links.add(link)
                article = {
                    "source": source,
                    "title": entry.get("title", "No title"),
                    "link": link,
                    "published": entry.get("published", "Unknown"),
                    "summary": entry.get("summary", "")
                }

                if is_relevant(article):
                    all_articles.append(article)

        except Exception as error:
            print(f"Error fetching {source}: {error}")

    print(f"\nTotal articles collected: {len(all_articles)}")

    return all_articles
