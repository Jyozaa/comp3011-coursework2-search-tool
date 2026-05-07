from src.crawler import crawl, find_next_page_url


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
