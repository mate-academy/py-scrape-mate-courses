from dataclasses import dataclass
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup


@dataclass
class Course:
    name: str
    short_description: str
    duration: str


def get_all_courses() -> list[Course]:
    request = Request(
        "https://mate.academy/",
        headers={"Accept-Language": "uk"},
    )
    with urlopen(request, timeout=15) as response:
        page = BeautifulSoup(response.read(), "html.parser")

    return [
        Course(
            name=card.select_one("h3").get_text(" ", strip=True),
            short_description=card.select_one(
                'p[class*="_description"]'
            ).get_text(" ", strip=True),
            duration=card.select_one(
                'p[class*="_duration"]'
            ).get_text(" ", strip=True),
        )
        for card in page.select('a:has([data-qa="profession-card"])')
    ]
