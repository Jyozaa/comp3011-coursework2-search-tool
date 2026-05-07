"""Command-line interface for the coursework search tool."""

from typing import Any, Optional

from src.crawler import CrawlerError, crawl
from src.indexer import DEFAULT_INDEX_PATH, build_index, load_index, save_index
from src.search import format_find_results, format_word_entry


HELP_TEXT = """Commands:
  build              Fetch pages, build the index, and save data/index.json
  load               Load data/index.json
  print <word>       Print the inverted index entry for a word
  find <query terms> Find pages containing all query terms
  help               Show this help
  exit               Exit the program
"""


def handle_command(command: str, index_data: Optional[dict[str, Any]]) -> tuple[
    Optional[dict[str, Any]],
    bool,
]:
    """Run one interactive command and return the updated index and exit flag."""
    command = command.strip()

    if not command:
        return index_data, False

    command_name, _, argument = command.partition(" ")
    command_name = command_name.lower()

    if command_name == "build":
        try:
            pages = crawl(delay=6)
        except CrawlerError as error:
            print(f"Error: {error}")
            return index_data, False

        index_data = build_index(pages)
        save_index(index_data, DEFAULT_INDEX_PATH)
        page_count = index_data["metadata"]["pages_indexed"]
        word_count = index_data["metadata"]["unique_words"]
        print(
            f"Built index for {page_count} pages and {word_count} unique words."
        )
        print(f"Saved to {DEFAULT_INDEX_PATH}.")
        return index_data, False

    if command_name == "load":
        try:
            index_data = load_index(DEFAULT_INDEX_PATH)
        except FileNotFoundError as error:
            print(f"Error: {error}")
            return index_data, False

        page_count = index_data.get("metadata", {}).get("pages_indexed", 0)
        print(f"Loaded index from {DEFAULT_INDEX_PATH} ({page_count} pages).")
        return index_data, False

    if command_name == "print":
        if index_data is None:
            print("No index loaded. Use build or load first.")
        else:
            print(format_word_entry(index_data, argument))
        return index_data, False

    if command_name == "find":
        if index_data is None:
            print("No index loaded. Use build or load first.")
        else:
            print(format_find_results(index_data, argument))
        return index_data, False

    if command_name == "help":
        print(HELP_TEXT)
        return index_data, False

    if command_name in {"exit", "quit"}:
        print("Goodbye.")
        return index_data, True

    print("Unknown command. Type 'help' for available commands.")
    return index_data, False


def main() -> None:
    """Start the interactive command prompt."""
    index_data: Optional[dict[str, Any]] = None
    print("Quotes search tool. Type 'help' for commands.")

    while True:
        try:
            command = input("search> ")
        except (EOFError, KeyboardInterrupt):
            print()
            break

        index_data, should_exit = handle_command(command, index_data)
        if should_exit:
            break


if __name__ == "__main__":
    main()
