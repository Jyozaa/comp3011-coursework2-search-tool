"""Crawler for the public quotes.toscrape.com listing pages."""

from dataclasses import dataclass
from time import sleep
from typing import Callable, Optional
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup


SOURCE_WEBSITE = "https://quotes.toscrape.com/"


@dataclass
class PageContent:
    """Text collected from one public page."""

    url: str
    text: str


class CrawlerError(Exception):
    """Raised when a page cannot be fetched by the crawler."""


def fetch_page(url: str, session: Optional[requests.Session] = None) -> str:
    """Fetch one public HTML page and return its text."""
    http = session or requests

    try:
        response = http.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as error:
        raise CrawlerError(f"Could not fetch {url}: {error}") from error

    return response.text


def extract_text(html: str) -> str:
    """Extract readable page text from HTML."""
    soup = BeautifulSoup(html, "html.parser")
    return soup.get_text(" ", strip=True)


def find_next_page_url(html: str, current_url: str) -> Optional[str]:
    """Find the normal pagination 'Next' link, if one exists."""
    soup = BeautifulSoup(html, "html.parser")
    next_link = soup.select_one("li.next a")

    if next_link is None:
        return None

    href = next_link.get("href")
    if not href:
        return None

    next_url = urljoin(current_url, href)
    current_site = urlparse(SOURCE_WEBSITE)
    parsed_next = urlparse(next_url)

    if (
        parsed_next.scheme != current_site.scheme
        or parsed_next.netloc != current_site.netloc
    ):
        return None

    return next_url


def crawl(
    start_url: str = SOURCE_WEBSITE,
    delay: int = 6,
    sleep_func: Callable[[int], None] = sleep,
    session: Optional[requests.Session] = None,
    max_pages: Optional[int] = None,
) -> list[PageContent]:
    """
    Crawl public quote listing pages by following only the normal next links.

    The delay is applied between HTTP requests. Tests can pass delay=0 and a
    fake sleep function so they never wait.
    """
    pages: list[PageContent] = []
    visited: set[str] = set()
    current_url: Optional[str] = start_url

    while current_url is not None and current_url not in visited:
        html = fetch_page(current_url, session=session)
        visited.add(current_url)
        pages.append(PageContent(url=current_url, text=extract_text(html)))

        if max_pages is not None and len(pages) >= max_pages:
            break

        next_url = find_next_page_url(html, current_url)
        if next_url is None or next_url in visited:
            break

        sleep_func(delay)
        current_url = next_url

    return pages
