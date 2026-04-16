import requests
from typing import Optional
import re


class URLFetcher:
    def __init__(self, timeout: int = 30):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })
        self.timeout = timeout
        self._driver = None

    def resolve_redirect(self, url: str, max_redirects: int = 10) -> Optional[str]:
        current_url = url
        redirects_count = 0

        while redirects_count < max_redirects:
            try:
                response = self.session.get(current_url, timeout=self.timeout, allow_redirects=False)
                
                status = response.status_code
                
                if status in (301, 302, 303, 307, 308):
                    location = response.headers.get('Location')
                    if location:
                        if not location.startswith('http'):
                            from urllib.parse import urljoin
                            location = urljoin(current_url, location)
                        current_url = location
                        redirects_count += 1
                        continue

                if status == 200:
                    text = response.text
                    js_redirect = self._extract_js_redirect(text)
                    if js_redirect:
                        if not js_redirect.startswith('http'):
                            js_redirect = urljoin(current_url, js_redirect)
                        current_url = js_redirect
                        redirects_count += 1
                        continue
                    
                    return current_url

            except Exception as e:
                return current_url

        return current_url

    def _extract_js_redirect(self, html: str) -> Optional[str]:
        patterns = [
            r'window\.location\.href\s*=\s*["\']([^"\']+)["\']',
            r'window\.location\s*=\s*["\']([^"\']+)["\']',
            r'location\.href\s*=\s*["\']([^"\']+)["\']',
            r'meta\s+http-equiv\s*=\s*["\']refresh["\'][^>]*content\s*=\s*["\']\d+;\s*url=([^"\']+)["\']',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, html, re.IGNORECASE)
            if match:
                return match.group(1)
        
        return None

    def fetch_content(self, url: str) -> Optional[str]:
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            return response.text
        except Exception as e:
            return None

    def resolve_redirect_selenium(self, url: str) -> Optional[str]:
        try:
            from selenium import webdriver
            from selenium.webdriver.chrome.options import Options
            from selenium.webdriver.chrome.service import Service
            from webdriver_manager.chrome import ChromeDriverManager
            import time

            options = Options()
            options.add_argument('--headless')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-gpu')
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')

            driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
            driver.get(url)
            time.sleep(3)
            result = driver.current_url
            driver.quit()
            return result
        except Exception as e:
            return None
