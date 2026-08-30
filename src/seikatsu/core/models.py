from dataclasses import dataclass
from datetime import datetime


@dataclass
class Article:
    title: str
    url: str
    published: datetime | None
    source: str
    category: str
