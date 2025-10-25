import pytest
from unittest.mock import Mock, patch

from infrastructure.http.http_client import HttpClient
from infrastructure.repository.wool_repository import WoolRepository
from application.scraper_service import ScraperService


@pytest.fixture
def mock_client():
    return Mock(spec=HttpClient)


@pytest.fixture
def mock_repository():
    return Mock(spec=WoolRepository)


class TestScraperService:
    """Simple unit tests for ScraperService class."""

    @patch('application.scraper_service.ALLOWED_WOOL_BALL_PRODUCTS', {
        'DMC': ['Natura XL']
    })
    @patch('application.scraper_service.WollplatzParser')
    def test_scrape_all_products(self, mock_parser_class, mock_client, mock_repository):
        """Test scraping products."""
        # Setup
        mock_client.get.return_value = "<html>test</html>"
        mock_wool_ball = Mock()
        mock_parser_class.parse_product_page.return_value = mock_wool_ball
        
        service = ScraperService(client=mock_client, repository=mock_repository)
        
        # Execute
        service.scrape_all_products()
        
        # Verify
        mock_client.get.assert_called_once()
        mock_parser_class.parse_product_page.assert_called_once()
        mock_repository.save.assert_called_once_with(mock_wool_ball)
