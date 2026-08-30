from datetime import datetime, timedelta, timezone

from seikatsu.core.models import Article
from seikatsu.tools.morning.filter import filter_recent


def _make_article(published: datetime | None) -> Article:
    return Article(
        title="t",
        url="https://example.com",
        published=published,
        source="s",
        category="c",
    )


def test_filter_recent_includes_exactly_24h_boundary():
    now = datetime(2026, 8, 25, 8, 0, tzinfo=timezone.utc)  # 2026-08-25 is a Tuesday
    article = _make_article(now - timedelta(hours=24))

    assert filter_recent([article], now) == [article]


def test_filter_recent_excludes_just_over_24h():
    now = datetime(2026, 8, 25, 8, 0, tzinfo=timezone.utc)
    article = _make_article(now - timedelta(hours=25))

    assert filter_recent([article], now) == []


def test_filter_recent_monday_uses_72h_window():
    now = datetime(2026, 8, 24, 8, 0, tzinfo=timezone.utc)  # 2026-08-24 is a Monday (JST)
    article = _make_article(now - timedelta(hours=70))

    assert filter_recent([article], now) == [article]


def test_filter_recent_drops_articles_without_published_date():
    now = datetime(2026, 8, 25, 8, 0, tzinfo=timezone.utc)
    article = _make_article(None)

    assert filter_recent([article], now) == []
