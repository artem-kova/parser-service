# Parser Service - Wool Comparison Scraper

## Project Overview

This project is a **web scraper** for wool products (currently only supports [https://www.wollplatz.de](https://www.wollplatz.de) with WollplatzParser). It is designed to collect product information such as price, availability, needle size, and composition for a predefined list of wool brands and types. The goal is to provide a structured dataset that can be used for comparison or further analysis.

The architecture is modular and follows a layered design:

* **Presentation / Entry Point:** `bin/run_parser.py` boots the scraper.
* **Application Layer:** `ScraperService` orchestrates fetching, parsing, and storing data.
* **Domain Layer:** `WoolBall` dataclass defines the product entity and validation.
* **Infrastructure Layer:**

  * `HttpClient` handles HTTP requests.
  * `WollplatzParser` parses HTML pages.
  * `WoolRepository` saves the data (currently saves into CSV format).

![Architecture](architecture.png)

## Getting Started

### Prerequisites

* Python 3.12
* ChromeDriver installed and available in your PATH (required for Selenium-based scraping if needed).
* Dependencies installed:

```bash
make setup
```

### Running the Scraper

```bash
python3 bin/run_parser.py
```

### Output

* Scraped data is stored in CSV format at:

```
.data/wool_balls.csv
```

* The CSV contains the following columns:

  * `brand`
  * `name`
  * `price`
  * `availability`
  * `needle_size`
  * `composition`

## Notes

* Currently, the scraper only supports Wollplatz. Future improvements include supporting multiple wool websites by injecting different parsers and URL builders.
* The scraper is structured to allow easy extension, robust error handling, and logging.
* For testing purposes, the project includes unit tests for parsers and the scraping service.

## Next Steps

* Make the application to work with Docker (currently cannot resolve Chrome dependencies for such setup)
* Implement multi-page scraping (pagination).
* Implement algorithm to allow scraping partially matching strings ("Special double knit" = "Special DK")
* Add database persistence (PostgreSQL).
* Improve configuration
* Robust resource management (terraform structure for DB eg, RDS management)
* Add CLI arguments for filtering by brand or product.
* Improve logging and monitoring for large-scale scraping.
* Improve tests (once DB is in place add integration tests)
