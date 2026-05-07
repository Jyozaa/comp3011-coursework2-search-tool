# COMP3011 Quotes Search Tool

## Project Overview

This is a Python command-line search and indexing tool for the fixed public educational website:

https://quotes.toscrape.com/

The tool fetches the normal quote listing pages, follows only the standard pagination links, builds an inverted index of words found on those pages, and lets the user print index entries or search for pages containing query words.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows PowerShell, activate the virtual environment with:

```bash
.venv\Scripts\Activate.ps1
```

## Dependencies

- `requests` for simple public HTTP GET requests
- `beautifulsoup4` for HTML parsing
- `pytest` for tests

## Usage

Run the interactive command-line tool:

```bash
python -m src.main
```

Example session:

```text
search> build
search> load
search> print nonsense
search> find indifference
search> find good friends
search> help
search> exit
```

### Commands

- `build` fetches the public quote listing pages, builds the index, and saves it to `data/index.json`.
- `load` loads the saved index from `data/index.json`.
- `print <word>` prints the inverted index entry for one word.
- `find <query terms>` returns pages containing all query terms.
- `help` prints the available commands.
- `exit` exits the program.

## Testing

Run the tests with:

```bash
pytest
```

The tests use mocked HTML and mocked responses. They do not depend on live website access.

## Project Structure

```text
src/
  crawler.py
  indexer.py
  search.py
  main.py
tests/
  test_crawler.py
  test_indexer.py
  test_search.py
data/
  index.json
requirements.txt
README.md
```

## Design Decisions

- The code is split into crawler, indexer, search, and CLI modules so each part is easy to explain and test.
- The crawler follows only `li.next a` pagination links on `https://quotes.toscrape.com/`.
- The crawler checks that pagination stays on the same website.
- The delay defaults to 6 seconds for real builds but can be set to 0 in tests.
- Tokenisation uses a simple regular expression and converts all words to lowercase.
- Search is case-insensitive because both the index and queries are normalised to lowercase.
- Multi-word search returns only pages containing all query terms.
- Results are ranked by the total frequency of the query words on each page.

## Inverted Index

The index maps each word to the pages where it appears. For each word and page URL, the tool stores:

- `frequency`: how many times the word appears on that page
- `positions`: the zero-based word positions where it appears

Example:

```json
{
  "word": {
    "https://quotes.toscrape.com/": {
      "frequency": 3,
      "positions": [4, 15, 28]
    }
  }
}
```

The saved `data/index.json` file also contains metadata:

- source website
- number of pages indexed
- number of unique words
- build timestamp

## Six-Second Delay

The `build` command uses a 6-second delay between real HTTP requests. This is implemented in the crawler as a configurable `delay` argument, with a default value of 6 seconds. Tests pass `delay=0` and use a fake sleep function so the tests can check that the delay is called without actually waiting.

## GenAI Declaration Placeholder

Add your final GenAI declaration here according to your university's coursework policy.
