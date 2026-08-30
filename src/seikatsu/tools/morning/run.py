from datetime import datetime, timezone
from pathlib import Path

import feedparser

from seikatsu.core.config import load_yaml
from seikatsu.core.models import Article
from seikatsu.tools.morning.filter import filter_recent

SOURCES_PATH = Path("config/sources.yaml")


def _to_datetime(struct_time) -> datetime | None:
    if struct_time is None:
        return None
    return datetime(*struct_time[:6], tzinfo=timezone.utc)


def parse_feed(feed: feedparser.FeedParserDict, category: str) -> list[Article]:
    source_name = feed.feed.get("title", "")
    return [
        Article(
            title=entry["title"],
            url=entry["link"],
            published=_to_datetime(entry.get("published_parsed")),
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
            if feed.entries:
                print(f"{category} {url} {len(feed.entries)}件")
            else:
                reason = feed.get("bozo_exception", "取得件数0件")
                print(f"{category} {url} ERROR {reason}")


def main() -> None:
    articles = fetch_articles()
    recent = filter_recent(articles, datetime.now(timezone.utc))
    for article in recent:
        print(article.category, article.title, article.url)
