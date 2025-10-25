import logging
import time

from infrastructure.http.http_client import HttpClient
from infrastructure.parsers.html_parser import WollplatzParser
from infrastructure.repository import WoolRepository
from config.constants import ALLOWED_WOOL_BALL_PRODUCTS

logger = logging.getLogger(__name__)


# TODO decouple parsing logic by passing self.parser and  self.url_builder
class ScraperService:
    def __init__(self, client: HttpClient, repository: WoolRepository = None):
        self.client = client
        self.repository = repository

    def scrape_all_products(self):
        try:
            logger.info("Visiting main page to handle cookies...")
            main_page = self.client.get("https://www.wollplatz.de/")
            logger.info("Main page loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load main page: {e}")
            return

        for brand, names in ALLOWED_WOOL_BALL_PRODUCTS.items():
            for name in names:
                search_url = f"https://www.wollplatz.de/wolle?#sqr:({name.replace(' ', '+')})"
                html = self.client.get(search_url)
                wool_ball = WollplatzParser.parse_product_page(html, brand, name)
                self.repository.save(wool_ball)
                time.sleep(2)
