from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from seikatsu.core.models import Article

JST = ZoneInfo("Asia/Tokyo")


def filter_recent(articles: list[Article], now: datetime) -> list[Article]:
    now_jst = now.astimezone(JST)
    hours = 72 if now_jst.weekday() == 0 else 24
    cutoff = now_jst - timedelta(hours=hours)

    return [
        article
        for article in articles
        if article.published is not None and article.published.astimezone(JST) >= cutoff
    ]
