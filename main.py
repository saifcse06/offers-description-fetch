import sys
from pathlib import Path

from src.fetcher import URLFetcher
from src.scraper import OfferScraper
from src.exporter import ResultExporter


def main():
    urls_file = Path('urls.txt')
    if not urls_file.exists():
        print("Error: urls.txt not found")
        sys.exit(1)

    urls = [line.strip() for line in urls_file.read_text().splitlines() if line.strip()]
    if not urls:
        print("No URLs found in urls.txt")
        sys.exit(1)

    fetcher = URLFetcher()
    scraper = OfferScraper()
    exporter = ResultExporter()

    results = []
    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] Processing: {url}")

        final_url = fetcher.resolve_redirect(url)
        if not final_url:
            print(f"  Failed to resolve redirect")
            results.append({
                'original_url': url,
                'final_url': None,
                'title': None,
                'description': None,
                'error': 'Failed to resolve redirect'
            })
            continue

        print(f"  Final URL: {final_url}")

        html = fetcher.fetch_content(final_url)
        if not html:
            print(f"  Failed to fetch content")
            results.append({
                'original_url': url,
                'final_url': final_url,
                'title': None,
                'description': None,
                'error': 'Failed to fetch content'
            })
            continue

        data = scraper.parse(html)
        if data and data.get('description'):
            desc = data.get('description', '')[:80]
            print(f"  Title: {data.get('title', 'N/A')}")
            print(f"  Description: {desc}...")
            results.append({
                'original_url': url,
                'final_url': final_url,
                'title': data.get('title'),
                'description': data.get('description'),
                'error': None
            })
        else:
            print(f"  No data extracted")
            results.append({
                'original_url': url,
                'final_url': final_url,
                'title': None,
                'description': None,
                'error': 'No data extracted'
            })

    json_path = exporter.save_json(results)
    csv_path = exporter.save_csv(results)

    print(f"\nDone! Results saved to:")
    print(f"  - {json_path}")
    if csv_path:
        print(f"  - {csv_path}")


if __name__ == '__main__':
    main()
