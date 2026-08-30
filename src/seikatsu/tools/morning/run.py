from pathlib import Path

import feedparser

from seikatsu.core.config import load_yaml
from seikatsu.core.models import Article

SOURCES_PATH = Path("config/sources.yaml")


def fetch_articles() -> list[Article]:
    sources = load_yaml(SOURCES_PATH)
    articles: list[Article] = []
    for category, urls in sources.items():
        for url in urls:
            feed = feedparser.parse(url)
            source_name = feed.feed.get("title", "")
            for entry in feed.entries:
                articles.append(
                    Article(
                        title=entry["title"],
                        url=entry["link"],
                        published=entry.get("published", ""),
                        source=source_name,
                        category=category,
                    )
                )
    return articles


def main() -> None:
    for article in fetch_articles():
        print(article.category, article.title, article.url)
