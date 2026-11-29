from __future__ import annotations

import doctest
from bs4 import BeautifulSoup, Tag


def extract_pharmacy_name(soup: BeautifulSoup) -> str | None:
    """Extract the pharmacy title text if present, otherwise return None.

    >>> html = '<div><p class="list-title"> CVS Pharmacy </p></div>'
    >>> extract_pharmacy_name(BeautifulSoup(html, "html.parser"))
    'CVS Pharmacy'
    >>> extract_pharmacy_name(BeautifulSoup("<div></div>", "html.parser")) is None
    True
    """
    title_tag: Tag | None = soup.find("p", {"class": "list-title"})
    if title_tag is None:
        return None
    return title_tag.get_text(strip=True)


if __name__ == "__main__":
    doctest.testmod()
