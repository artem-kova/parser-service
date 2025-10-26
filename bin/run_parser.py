import logging
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))

from application.containers import Core

logger = logging.getLogger(__name__)


def main():
    logger.info("Starting Wool Parser Service")
    
    # Initialize container
    container = Core()
    
    # Get the scraper service from container
    scraper_service = container.scraper_service()

    # Run the scraper
    try:
        scraper_service.scrape_all_products()
        logger.info("Scraping completed successfully")
    except Exception as e:
        logger.error(f"Scraping failed: {e}")
        raise


if __name__ == "__main__":
    # TODO remove, using to log into console
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s [%(levelname)s] %(name)s: %(message)s'
    )
    main()