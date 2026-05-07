from pathlib import Path

from src.crawler import PageContent
from src.indexer import build_index, load_index, save_index, tokenise


def test_tokenisation_uses_lowercase_and_ignores_punctuation():
    text = "Good friends, GOOD times! Page 2."

    assert tokenise(text) == ["good", "friends", "good", "times", "page", "2"]


def test_index_counts_frequency_and_positions_case_insensitively():
    pages = [
        PageContent(
            url="https://quotes.toscrape.com/",
            text="Good friends are good.",
        )
    ]

    index_data = build_index(pages)
    good_entry = index_data["index"]["good"]["https://quotes.toscrape.com/"]

    assert good_entry["frequency"] == 2
    assert good_entry["positions"] == [0, 3]
    assert index_data["metadata"]["pages_indexed"] == 1
    assert index_data["metadata"]["unique_words"] == 3


def test_save_and_load_json(tmp_path: Path):
    path = tmp_path / "index.json"
    index_data = build_index([
        PageContent(url="https://quotes.toscrape.com/", text="Simple test")
    ])

    save_index(index_data, path)
    loaded = load_index(path)

    assert loaded["index"]["simple"]["https://quotes.toscrape.com/"]["frequency"] == 1
