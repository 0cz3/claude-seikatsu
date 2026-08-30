from pathlib import Path

import feedparser

from seikatsu.tools.morning.run import parse_feed

FIXTURE_PATH = Path(__file__).parent / "fixtures" / "sample_feed.xml"


def test_parse_feed_extracts_articles():
    feed = feedparser.parse(FIXTURE_PATH)

    articles = parse_feed(feed, category="ai_dev")

    assert len(articles) == 2
    assert articles[0].title == "最初の記事"
    assert articles[0].url == "https://example.com/articles/1"
    assert articles[0].category == "ai_dev"
    assert articles[0].source == "Sample Feed"
