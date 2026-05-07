"""Search helpers for the inverted index."""

from typing import Any

from src.indexer import tokenise


def get_word_entry(index_data: dict[str, Any], word: str) -> dict[str, Any]:
    """Return the inverted index entry for one word."""
    words = tokenise(word)
    if not words:
        return {}
    return index_data.get("index", {}).get(words[0], {})


def format_word_entry(index_data: dict[str, Any], word: str) -> str:
    """Create printable text for one index entry."""
    words = tokenise(word)
    if not words:
        return "Please enter a word to print."

    normalised_word = words[0]
    entry = get_word_entry(index_data, normalised_word)

    if not entry:
        return f"No index entry found for '{normalised_word}'."

    lines = [f"Index entry for '{normalised_word}':"]
    for url, details in sorted(entry.items()):
        frequency = details["frequency"]
        positions = details["positions"]
        lines.append(f"- {url}: frequency={frequency}, positions={positions}")

    return "\n".join(lines)


def print_word_entry(index_data: dict[str, Any], word: str) -> None:
    """Print one word's inverted index entry."""
    print(format_word_entry(index_data, word))


def find_pages(index_data: dict[str, Any], query: str) -> list[dict[str, Any]]:
    """Find pages containing all query terms, ranked by total frequency."""
    terms = tokenise(query)
    unique_terms = list(dict.fromkeys(terms))

    if not unique_terms:
        return []

    index = index_data.get("index", {})
    entries = [index.get(term, {}) for term in unique_terms]

    if any(not entry for entry in entries):
        return []

    matching_urls = set(entries[0].keys())
    for entry in entries[1:]:
        matching_urls &= set(entry.keys())

    results: list[dict[str, Any]] = []
    for url in matching_urls:
        matches = {
            term: index[term][url]["frequency"]
            for term in unique_terms
        }
        score = sum(matches.values())
        results.append({"url": url, "score": score, "matches": matches})

    return sorted(results, key=lambda result: (-result["score"], result["url"]))


def format_find_results(index_data: dict[str, Any], query: str) -> str:
    """Create printable text for find results."""
    if not tokenise(query):
        return "Please enter one or more search terms."

    results = find_pages(index_data, query)
    if not results:
        return f"No pages found for '{query}'."

    lines = [f"Results for '{query}':"]
    for result in results:
        match_text = ", ".join(
            f"{word}={frequency}"
            for word, frequency in result["matches"].items()
        )
        lines.append(
            f"- {result['url']} (score={result['score']}; {match_text})"
        )

    return "\n".join(lines)
