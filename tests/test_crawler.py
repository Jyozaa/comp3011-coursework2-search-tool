import pytest
import requests

from src.crawler import CrawlerError, crawl, fetch_page, find_next_page_url


class MockResponse:
    def __init__(self, text):
        self.text = text

    def raise_for_status(self):
        return None


class MockSession:
    def __init__(self, pages):
        self.pages = pages
        self.requested_urls = []

    def get(self, url, timeout):
        self.requested_urls.append(url)
        return MockResponse(self.pages[url])


class ErrorSession:
    def get(self, url, timeout):
        raise requests.RequestException("network unavailable")


def test_pagination_uses_mocked_html_and_delay():
    first_url = "https://quotes.toscrape.com/"
    second_url = "https://quotes.toscrape.com/page/2/"
    pages = {
        first_url: """
            <html><body>
            <div class="quote">First quote</div>
            <li class="next"><a href="/page/2/">Next</a></li>
            </body></html>
        """,
        second_url: """
            <html><body>
            <div class="quote">Second quote</div>
            </body></html>
        """,
    }
    session = MockSession(pages)
    sleep_calls = []

    crawled_pages = crawl(
        delay=0,
        sleep_func=sleep_calls.append,
        session=session,
    )

    assert session.requested_urls == [first_url, second_url]
    assert sleep_calls == [0]
    assert [page.url for page in crawled_pages] == [first_url, second_url]
    assert "First quote" in crawled_pages[0].text
    assert "Second quote" in crawled_pages[1].text


def test_next_page_must_stay_on_quotes_website():
    html = '<li class="next"><a href="https://example.com/page/2/">Next</a></li>'

    assert find_next_page_url(html, "https://quotes.toscrape.com/") is None


def test_fetch_page_handles_request_errors_gracefully():
    url = "https://quotes.toscrape.com/"

    with pytest.raises(CrawlerError) as error:
        fetch_page(url, session=ErrorSession())

    assert "Could not fetch https://quotes.toscrape.com/" in str(error.value)
    assert "network unavailable" in str(error.value)
