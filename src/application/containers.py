from dependency_injector import containers, providers

from config.config import Config
from infrastructure.http.selenium_client import SeleniumHttpClient
from infrastructure.parsers.html_parser import WollplatzParser
from infrastructure.repository.wool_repository import WoolRepository
from application.scraper_service import ScraperService


class Core(containers.DeclarativeContainer):
    """Application dependency injection container."""

    # Configuration
    config = providers.Singleton(Config)
    
    # Infrastructure
    # TODO: Singleton good for sequential scraping, consider changing later
    http_client = providers.Singleton(
        SeleniumHttpClient,
        timeout=10,
        headless=True  # use headless browser
    )
    
    wool_repository = providers.Singleton(WoolRepository)
    
    # Application services
    # TODO: consider using Factory for ScraperService in case multiple scraper configs needed
    scraper_service = providers.Singleton(
        ScraperService,
        client=http_client,
        repository=wool_repository
    )
