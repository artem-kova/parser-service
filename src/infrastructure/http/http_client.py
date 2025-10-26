import requests
from requests.exceptions import (
    RequestException,
    HTTPError,
    Timeout
)

import logging

from infrastructure.errors import HttpClientError

logger = logging.getLogger(__name__)

# Decided to switch to Selenium as requests will not work with https://www.wollplatz.de/
class HttpClient:
    """Simple HTTP client for fetching web pages."""

    def __init__(self, timeout: int = 10, headers: dict | None = None):
        self.timeout = timeout
        self.session = requests.Session()
        # TODO: add rotating or randomize User-Agents for scraping frequently to avoid blocks
        self.headers = headers or {
            "User-Agent": "Mozilla/5.0 (compatible; WoolScraper/1.0)"
        }

    # TODO if needed add a setter for cookie consent mode
    def _handle_cookie_consent():
        pass

    # TODO: add retry logic
    def get(self, url: str) -> str:
        """Fetches the raw HTML content of the given URL."""
        try:
            response = requests.get(
                url, headers=self.headers, timeout=self.timeout
            )
            response.raise_for_status()  # Raise for HTTP errors
            return response.text
        except HTTPError as e:
            logger.error(f"HTTP error fetching {url}: {e}")
            raise HttpClientError(f"HTTP error for URL {url}: {e}") from e
        except Timeout as e:
            logger.error(f"Timeout fetching {url}")
            raise HttpClientError(f"Timeout for URL {url}") from e
        except RequestException as e:
            logger.error(f"Request exception fetching {url}")
            raise HttpClientError(f"Request failed for URL {url}: {e}") from e
        except Exception as e:
            logger.error(f"Unexpected error fetching {url}: {e}")
            raise HttpClientError(f"Unexpected failure for URL {url}: {e}")

    def close(self):
        self.session.close()
    
    def __del__(self):
        self.close()