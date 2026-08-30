from pathlib import Path

import feedparser

from seikatsu.core.config import load_yaml
from seikatsu.core.models import Article

SOURCES_PATH = Path("config/sources.yaml")


def parse_feed(feed: feedparser.FeedParserDict, category: str) -> list[Article]:
    source_name = feed.feed.get("title", "")
    return [
        Article(
            title=entry["title"],
            url=entry["link"],
            published=entry.get("published", ""),
            source=source_name,
            category=category,
        )
        for entry in feed.entries
    ]


def fetch_articles() -> list[Article]:
    sources = load_yaml(SOURCES_PATH)
    articles: list[Article] = []
    for category, urls in sources.items():
        for url in urls:
            feed = feedparser.parse(url)
            articles.extend(parse_feed(feed, category))
    return articles


def check_sources() -> None:
    sources = load_yaml(SOURCES_PATH)
    for category, urls in sources.items():
        for url in urls:
            feed = feedparser.parse(url)
            if feed.bozo:
                print(f"{category} {url} ERROR {feed.bozo_exception}")
            else:
                print(f"{category} {url} {len(feed.entries)}件")


def main() -> None:
    for article in fetch_articles():
        print(article.category, article.title, article.url)
