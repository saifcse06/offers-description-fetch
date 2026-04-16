from bs4 import BeautifulSoup
from typing import Optional, Dict
import re


class OfferScraper:
    def __init__(self):
        self.description_selectors = [
            'meta[name="description"]',
            'meta[property="og:description"]',
            'meta[name="twitter:description"]',
        ]

    def parse(self, html: str) -> Optional[Dict[str, str]]:
        try:
            soup = BeautifulSoup(html, 'lxml')
            data = {
                'title': self._extract_title(soup),
                'description': self._extract_description(soup),
            }
            return data if data['title'] or data['description'] else None
        except Exception:
            return None

    def _extract_title(self, soup: BeautifulSoup) -> Optional[str]:
        title = soup.find('meta', property='og:title')
        if title:
            return title.get('content', '').strip()
        title = soup.find('title')
        if title:
            return title.text.strip()
        return None

    def _extract_description(self, soup: BeautifulSoup) -> Optional[str]:
        for selector in self.description_selectors:
            meta = soup.select_one(selector)
            if meta:
                content = meta.get('content', '').strip()
                if content:
                    return content
        
        for p in soup.find_all('p')[:3]:
            text = p.get_text(strip=True)
            if len(text) > 50:
                return text
        
        return None