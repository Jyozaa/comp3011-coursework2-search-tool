from src.crawler import PageContent
from src.indexer import build_index
from src.search import (
    find_pages,
    format_find_results,
    format_word_entry,
    print_word_entry,
)


def sample_index():
    return build_index([
        PageContent(
            url="https://quotes.toscrape.com/",
            text="Good friends show good kindness",
        ),
        PageContent(
            url="https://quotes.toscrape.com/page/2/",
            text="Friends value indifference less than kindness",
        ),
    ])


def test_print_behaviour_is_case_insensitive(capsys):
    print_word_entry(sample_index(), "GOOD")
    output = capsys.readouterr().out

    assert "Index entry for 'good'" in output
    assert "frequency=2" in output


def test_print_non_existent_word():
    output = format_word_entry(sample_index(), "nonsense")

    assert output == "No index entry found for 'nonsense'."


def test_find_single_word_ranks_by_frequency():
    results = find_pages(sample_index(), "good")

    assert results == [
        {
            "url": "https://quotes.toscrape.com/",
            "score": 2,
            "matches": {"good": 2},
        }
    ]


def test_find_multi_word_query_requires_all_terms():
    results = find_pages(sample_index(), "good friends")

    assert results == [
        {
            "url": "https://quotes.toscrape.com/",
            "score": 3,
            "matches": {"good": 2, "friends": 1},
        }
    ]


def test_find_empty_query():
    assert find_pages(sample_index(), "") == []
    assert format_find_results(sample_index(), "") == (
        "Please enter one or more search terms."
    )


def test_find_non_existent_word():
    assert find_pages(sample_index(), "nonsense") == []
    assert format_find_results(sample_index(), "nonsense") == (
        "No pages found for 'nonsense'."
    )
