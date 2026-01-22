<h3 style="color: red;">This repo is 100% vibe coded, don't judge it, as it does not work (not even near) perfectly. I was just playing with OpenCode. I used Gemini 3 Pro.</h3>

# URV Intranet AI Assistant


A CLI tool that helps students and staff retrieve information from the URV (Universitat Rovira i Virgili) Intranet using natural language. It combines **Playwright** for authenticated searching and **Google Gemini** for summarizing the results.

## Features

-   **Natural Language Search:** Ask questions in plain text (Catalan, Spanish, English).
-   **SSO Integration:** Handles URV's Single Sign-On via a browser-based login flow.
-   **Content Extraction:** Scrapes text from both HTML pages and PDF documents.
-   **AI Summarization:** Uses Google Gemini (via `google-genai`) to synthesize answers from multiple documents.

## Prerequisites

-   Python 3.8+
-   A Google Gemini API Key (Get one from [Google AI Studio](https://aistudio.google.com/))
-   Access to URV Intranet credentials

## Installation

1.  **Clone the repository** (if applicable) or navigate to the project folder.

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Install Playwright browsers:**
    ```bash
    playwright install chromium
    ```

5.  **Configure Environment:**
    Copy the example environment file and add your API key.
    ```bash
    cp .env.example .env
    ```
    Edit `.env` and set `GEMINI_API_KEY=your_actual_key`.

## Usage

### 1. Authenticate
Before searching, you must log in to create a session. This opens a visible browser window where you can enter your URV credentials.

```bash
python -m src.main --login
```
*The session is saved to `session.json` and reused for future queries.*

### 2. Search
Run the tool with your question.

```bash
python -m src.main "Com puc demanar un permís de paternitat?"
```

or

```bash
python -m src.main "Quins sòn les agències disponibles per a contractar viatges per projectes?"
```

## Project Structure

-   `src/auth.py`: Handles browser-based login and session management.
-   `src/scraper.py`: Performs searches on the intranet and extracts content.
-   `src/llm.py`: Interfaces with the Google Gemini API.
-   `src/main.py`: CLI entry point.

## Troubleshooting

-   **Login issues:** If the search fails, try running with `--login` again to refresh the session cookies.
-   **Search bar not found:** The scraper looks for specific search bar selectors on the URV dashboard. If the intranet layout changes, `src/scraper.py` may need updating.
-   **Gemini Errors:** Ensure your API key is valid and you have access to the `gemini-2.0-flash` model.

## License

[MIT](LICENSE)
