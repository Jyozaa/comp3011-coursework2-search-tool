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

The `build` command makes real HTTP requests to the public coursework website.
Because the crawler waits 6 seconds between paginated requests, a full build can
take about one minute.

### Commands

- `build` fetches the public quote listing pages, builds the index, and saves it to `data/index.json`.
- `load` loads the saved index from `data/index.json`.
- `print <word>` prints the inverted index entry for one word.
- `find <query terms>` returns pages containing all query terms.
- `help` prints the available commands.
- `exit` exits the program.

Example search output:

```text
search> find good friends
Results for 'good friends':
- https://quotes.toscrape.com/ (score=3; good=2, friends=1)
```

## Testing

Run the tests with:

```bash
pytest
```

The tests use mocked HTML and mocked responses. They do not depend on live website access.

The test suite covers:

- tokenisation, lowercasing, and punctuation handling
- frequency counting and word positions
- saving and loading JSON
- print and find behaviour
- single-word and multi-word search
- empty queries and missing words
- pagination using mocked HTML
- checking that the delay function is called without actually waiting 6 seconds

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

## Limitations

- The tool is intentionally limited to the normal public listing pages on `https://quotes.toscrape.com/`.
- It does not attempt login, hidden endpoint discovery, security testing, or any unrelated website functionality.
- If the website is unavailable during a real `build`, the program shows a clear crawler error instead of continuing with an incomplete index.

## Video Demonstration Checklist

A short demonstration could cover:

1. Show the project structure and explain the four modules in `src/`.
2. Run `python -m src.main`.
3. Demonstrate `load`, `print <word>`, and `find <query terms>`.
4. Explain how `build` crawls the public pages and saves `data/index.json`.
5. Open `data/index.json` and point out metadata, frequency, positions, and URLs.
6. Run `pytest` and explain that crawler tests use mocked HTML/responses.
7. Briefly explain the 6-second delay and why tests do not wait.
8. Summarise the GenAI declaration and personal verification of the code.

## Use of Generative AI

Generative AI tools were used during the development of this coursework as an assisting tool. I used ChatGPT to help interpret the coursework requirements, plan the project structure, suggest possible implementations, and review parts of the code for clarity and correctness.

AI was mainly used for:
- breaking down the coursework brief into implementation tasks;
- suggesting a suitable modular structure using `crawler.py`, `indexer.py`, `search.py`, and `main.py`;
- helping design the inverted index data structure;
- suggesting pytest test cases for indexing, searching, saving/loading, and edge cases;
- improving documentation and README wording;
- helping identify potential issues in command-line behaviour and error handling.

All AI-generated suggestions were reviewed, tested, and modified before being included in the final project. I did not rely on AI output without checking that I understood how the code worked. In particular, I manually checked that the required commands worked, that the inverted index stored the expected frequency and position information, and that the tests matched the behaviour required by the coursework brief.

One limitation of using AI was that some suggestions were too general or went beyond the coursework requirements. For example, AI sometimes suggested extra features or more complex designs than necessary. I kept the final implementation focused on the required command-line search tool, using a simple and explainable design that I can justify in the video demonstration.

Using AI helped me understand the problem more clearly and gave me ideas for testing and structuring the code. However, debugging, verifying the output, adapting the implementation to the exact coursework requirements, and ensuring that I understood the final code remained my responsibility.
