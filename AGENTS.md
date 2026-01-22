# Agent Guidelines for URV Intranet Scrapper

This document provides essential instructions for autonomous coding agents operating within this repository. Follow these guidelines strictly to maintain codebase integrity and consistency.

## 1. Environment & Build

### Setup
- This project uses **Python**.
- Dependencies are managed via `requirements.txt`.
- A virtual environment is recommended (`venv`).

### Installation
To install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Application
To run the main scraper script:
```bash
python src/main.py
```
*Note: Ensure `PYTHONPATH` includes the root directory if running modules directly from root, or run as a module: `python -m src.main`.*

## 2. Testing & Quality Assurance

### Test Runner
- We use **pytest** for all testing.
- Tests are located in the `tests/` directory.

### Running Tests
**Run all tests:**
```bash
pytest
```

**Run a single test file:**
```bash
pytest tests/test_main.py
```

**Run a specific test case:**
```bash
pytest tests/test_main.py::test_get_page_title_success
```

**Run with verbose output (recommended for debugging):**
```bash
pytest -v
```

### Linting & Formatting
- We use **Ruff** for fast linting and formatting.

**Check for linting errors:**
```bash
ruff check .
```

**Fix auto-fixable linting errors:**
```bash
ruff check --fix .
```

**Format code:**
```bash
ruff format .
```

*Always run `ruff format .` and `ruff check .` before committing changes.*

## 3. Code Style & Conventions

### General Philosophy
- **Readability:** Code should be self-explanatory.
- **Simplicity:** Prefer simple solutions over complex abstractions.
- **Robustness:** Scrapers fail often due to network issues or layout changes. Handle exceptions gracefully.

### Naming Conventions
- **Files/Modules:** `snake_case.py`
- **Classes:** `PascalCase`
- **Functions/Variables:** `snake_case`
- **Constants:** `SCREAMING_SNAKE_CASE`

### Imports
- Group imports: Standard library -> Third-party -> Local application.
- Use absolute imports (e.g., `from src.utils import helper`) rather than relative imports where possible to avoid confusion.

### Type Hinting
- Use Python type hints for all function signatures.
- Use `typing` module for complex types (though built-in collection types `list`, `dict` are preferred in Python 3.9+).

**Example:**
```python
def fetch_data(url: str, retries: int = 3) -> dict[str, Any]:
    ...
```

### Error Handling
- Use specific exceptions (e.g., `requests.RequestException`) rather than bare `except:`.
- Log errors to `sys.stderr` or use a logging library, do not just `print()` errors to stdout.
- For a scraper, extensive error handling is critical. Ensure timeouts are set on all network requests.

### Documentation
- Add docstrings to all public modules, classes, and functions using the Google or Sphinx style.
- Docstrings should describe arguments, return values, and raised exceptions.

```python
def parse_html(content: str) -> list[str]:
    """
    Parses HTML content to extract links.

    Args:
        content: The raw HTML string.

    Returns:
        A list of extracted URL strings.
    """
    pass
```

## 4. Specific Scraper Guidelines

### Respectfulness
- Include a user-agent string identifying the bot.
- Respect `robots.txt` where applicable.
- Implement rate limiting (sleep between requests) to avoid overwhelming the target server.

### Selectors
- Prefer robust selectors (e.g., IDs, specific data attributes) over fragile XPath or long CSS chains.
- Use `BeautifulSoup` for static HTML.
- If the target uses heavy JavaScript, consider documenting the need for `Playwright` or `Selenium` in the `requirements.txt` and updating the tools.

## 5. File System Operations
- Always use absolute paths when reading/writing files using agent tools.
- Resolve paths relative to the project root: `/home/german/Dropbox/cloudlab/research2026/urv_intranet_scrapper`.

## 6. Git Workflow
- Commit messages should be imperative: "Add scraping logic", "Fix parser bug".
- Do not commit large scraped datasets or credentials (`.env`).

## 7. AI Agent specifics
- When asked to "fix" something, analyze the root cause first.
- If you add a new dependency, update `requirements.txt` immediately.
- If you add new functionality, add a corresponding test case in `tests/`.

---
*End of Guidelines*
