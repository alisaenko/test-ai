```markdown
This project is a command-line interface (CLI) tool for collecting news articles from websites, generating AI-powered metadata, storing them in a ChromaDB vector database, and performing semantic queries on the collected data.

## Features

- **Web Scraping**: Collects news articles from configurable sites using their sitemaps.
- **Dynamic Content Rendering**: Uses Playwright to handle JavaScript-heavy websites for robust scraping.
- **AI-Generated Metadata**: Leverages OpenAI's models to generate metadata (e.g., summaries, keywords) for each article.
- **Vector Storage**: Stores article content and metadata in ChromaDB, enabling powerful semantic search.
- **Simple CLI**: Provides easy-to-use commands for collecting articles and querying the database.

## Prerequisites

- Python 3.13 or higher
- `uv` package manager (or `pip`)
- An OpenAI API Key

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <your-repository-url>
    cd test-ai
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    uv sync
    ```
   *Note: You can install directly from `pyproject.toml` if your package manager supports it.*


3.  **Install the Playwright browser:**
    The application uses Playwright to scrape websites. You need to install the necessary browser binaries.
    ```bash
    uv run playwright install chromium
    ```

4.  **Set up environment variables:**
    Create a `.env` file in the root of the project to store your OpenAI API key.
    ```bash
    OPENAI_API_KEY="your-openai-api-key-here"
    ```

## Usage

The application is run from the `src` directory using the `main.py` script.

### Collecting Articles

To collect articles from a configured site (e.g., `bbc`), run the `collect` command.

```bash
python main.py collect --site bbc --max-items 5
```

**Options:**
- `--site`: The site to collect from (must match a section in `config.toml`). Defaults to `bbc`.
- `--max-items` or `-i`: The maximum number of articles to collect.
- `--verbose` or `-v`: Increase output verbosity. Use `-vv` or `-vvv` for more detail.
- `--dry-run` or `-n`: Run the collection process without saving anything to the database.

### Querying Articles

To search the collected articles, use the `query` command. The query will be performed against the documents stored in ChromaDB, returning the most semantically similar results.

```bash
python main.py query "latest developments in technology"
```

This will print the content of the top 2 most relevant articles found in the database.
```