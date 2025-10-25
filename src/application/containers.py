from dependency_injector import containers, providers

from config.config import Config
from infrastructure.http.http_client import HttpClient
from infrastructure.parsers.html_parser import WollplatzParser
from infrastructure.repository.wool_repository import WoolRepository
from application.scraper_service import ScraperService


class Core(containers.DeclarativeContainer):
    """Application dependency injection container."""

    # Configuration
    config = providers.Singleton(Config)
    
    # Infrastructure
    http_client = providers.Singleton(
        HttpClient,
        timeout=10,
        headers={
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
        "Accept-Encoding": "gzip, deflate",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "none",
        "Cache-Control": "max-age=0",
        # Add cookie consent bypass
        "Cookie": "cookieconsent_status=allow; cookieconsent_preferences_disabled=false",
    }
    )
    
    wool_repository = providers.Singleton(WoolRepository)
    
    # Application services
    # TODO: consider using Factory for ScraperService
    scraper_service = providers.Singleton(
        ScraperService,
        client=http_client,
        repository=wool_repository
    )
