import logging
import time

from infrastructure.http.http_client import HttpClient
from infrastructure.parsers.html_parser import WollplatzParser
from infrastructure.repository import WoolRepository
from config.constants import ALLOWED_WOOL_BALL_PRODUCTS

logger = logging.getLogger(__name__)


# TODO decouple parsing logic by passing self.parser and  self.url_builder
# TODO consider using context window for session managemnet, Selenium may not close driver
class ScraperService:
    def __init__(self, client: HttpClient, repository: WoolRepository = None):
        self.client = client
        self.repository = repository

    def scrape_all_products(self):
        for brand, names in ALLOWED_WOOL_BALL_PRODUCTS.items():
            for name in names:
                search_url = f"https://www.wollplatz.de/wolle/{brand}/{brand}-{name.replace(' ', '-')}"
                try: 
                    html = self.client.get(search_url)

                    wool_ball = WollplatzParser.parse_product_page(html, brand, name)
                    self.repository.save(wool_ball)
                except Exception as e:
                    logger.error(f"Failed to process {brand} {name} at {search_url}: {e}")
                    continue
                finally:
                    time.sleep(2)
