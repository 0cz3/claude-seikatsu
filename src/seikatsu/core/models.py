from dataclasses import dataclass


@dataclass
class Article:
    title: str
    url: str
    published: str
    source: str
    category: str
