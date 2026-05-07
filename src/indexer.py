"""Build, save, and load the inverted index."""

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

from src.crawler import PageContent, SOURCE_WEBSITE


DEFAULT_INDEX_PATH = Path("data/index.json")
TOKEN_RE = re.compile(r"\b[a-zA-Z0-9]+\b")


def tokenise(text: str) -> list[str]:
    """Split text into lowercase words and ignore punctuation."""
    return TOKEN_RE.findall(text.lower())


def build_index(
    pages: Iterable[PageContent],
    source_website: str = SOURCE_WEBSITE,
) -> dict[str, Any]:
    """Build an inverted index from page text."""
    index: dict[str, dict[str, dict[str, Any]]] = {}
    page_count = 0

    for page in pages:
        page_count += 1
        words = tokenise(page.text)

        for position, word in enumerate(words):
            page_entry = index.setdefault(word, {}).setdefault(
                page.url,
                {"frequency": 0, "positions": []},
            )
            page_entry["frequency"] += 1
            page_entry["positions"].append(position)

    metadata = {
        "source_website": source_website,
        "pages_indexed": page_count,
        "unique_words": len(index),
        "build_timestamp": datetime.now(timezone.utc).isoformat(),
    }

    return {"metadata": metadata, "index": index}


def save_index(index_data: dict[str, Any], path: Path = DEFAULT_INDEX_PATH) -> None:
    """Save the index as formatted JSON."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(index_data, file, indent=2, sort_keys=True)


def load_index(path: Path = DEFAULT_INDEX_PATH) -> dict[str, Any]:
    """Load the saved index, or raise FileNotFoundError if it is missing."""
    if not path.exists():
        raise FileNotFoundError(f"Index file not found: {path}")

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)
