# Offer Description Fetcher

A Python project to resolve URL redirects (including JavaScript redirects) and scrape offer descriptions from final URLs.

## Features

- Resolves HTTP 301/302/303/307/308 redirects
- Handles JavaScript-based redirects (`window.location.href`)
- Extracts title and description meta tags
- Falls back to page content parsing
- Exports results to JSON and CSV

## Requirements

- Python 3.8+
- Google Chrome (for Selenium fallback - optional)

## Installation

```bash
pip install -r requirements.txt
```

## Usage

1. Add your offer URLs to `urls.txt` (one URL per line)
2. Run the script:

```bash
python3 main.py
```

3. Results are saved to `output/offers.json` and `output/offers.csv`

## Project Structure

```
offers-description-fetch/
├── main.py           # Main entry point
├── urls.txt          # Input file with offer URLs
├── output/           # Output directory for results
├── src/
│   ├── __init__.py
│   ├── fetcher.py    # URL resolution (HTTP + JS redirects)
│   ├── scraper.py    # HTML parsing and description extraction
│   └── exporter.py   # Results export (JSON/CSV)
└── requirements.txt
```

## How It Works

1. **URL Resolution**: Fetches each URL and follows HTTP redirects
2. **JS Redirect Detection**: Parses HTML for `window.location.href` patterns
3. **Scraping**: Extracts title/description from meta tags or page content
4. **Export**: Saves results to JSON and CSV files

## Output Format

```json
{
  "original_url": "https://example.com/offer",
  "final_url": "https://target-site.com/promo",
  "title": "Offer Title",
  "description": "Offer description text...",
  "error": null
}
```
