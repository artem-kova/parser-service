import logging
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException

from infrastructure.errors import HttpClientError

logger = logging.getLogger(__name__)


class SeleniumHttpClient:
    """HTTP client using Selenium to bypass bot protection."""

    def __init__(self, timeout: int = 10, headless: bool = True):
        self.timeout = timeout
        self.headless = headless
        self.driver = None

    def _get_driver(self):
        """Get or create Chrome driver."""
        if self.driver is None:
            options = Options()
            
            if self.headless:
                options.add_argument('--headless')
            
            # Anti-detection options
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_experimental_option("excludeSwitches", ["enable-automation"])
            options.add_experimental_option('useAutomationExtension', False)
            options.add_argument('--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
            
            # Additional options to avoid detection
            options.add_argument('--disable-extensions')
            options.add_argument('--disable-plugins')
            options.add_argument('--disable-images')
            options.add_argument('--disable-gpu')
            options.add_argument('--disable-web-security')
            options.add_argument('--allow-running-insecure-content')
            
            try:
                # Try to use Chrome in headless mode
                self.driver = webdriver.Chrome(options=options)
                logger.info("Using Chrome driver")
                
                # Execute script to remove webdriver property
                self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            except WebDriverException as e:
                logger.error(f"Failed to create Chrome driver: {e}")
                # Fallback: try without Chrome (this will fail but give a clear error)
                raise HttpClientError(f"Chrome driver not available. Please install Chrome and ChromeDriver: {e}")
        
        return self.driver

    # TODO: add to handle retries properly
    # @retry((TimeoutException, ...), tries=3, delay=3)
    def get(self, url: str) -> str:
        """Fetch HTML content using Selenium."""
        driver = self._get_driver()
        
        try:
            logger.info(f"Loading URL with Selenium: {url}")
            driver.get(url)
            
            # Wait for page to load
            WebDriverWait(driver, self.timeout).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            
            # Handle cookie consent if present
            self._handle_cookie_consent(driver)
            
            # Get page source
            html = driver.page_source
            
            if not html or len(html) < 100:
                raise HttpClientError(f"Received empty or very short response from {url}")
            
            logger.info(f"Successfully loaded {url}, got {len(html)} characters")
            return html
            
        except TimeoutException as e:
            logger.error(f"Timeout loading {url}")
            raise HttpClientError(f"Timeout loading {url}") from e
        except WebDriverException as e:
            logger.error(f"WebDriver error loading {url}: {e}")
            raise HttpClientError(f"WebDriver error loading {url}: {e}") from e
        except Exception as e:
            logger.error(f"Unexpected error loading {url}: {e}")
            raise HttpClientError(f"Unexpected error loading {url}: {e}") from e

    def _handle_cookie_consent(self, driver):
        """Handle cookie consent dialogs."""
        try:
            # Common cookie consent selectors
            cookie_selectors = [
                "button[id*='cookie']",
                "button[class*='cookie']",
                "button[id*='consent']",
                "button[class*='consent']",
                "button[id*='accept']",
                "button[class*='accept']",
                "#cookieconsent:allow",
                ".cookie-consent button",
                "[data-testid*='cookie']",
            ]
            
            for selector in cookie_selectors:
                try:
                    button = WebDriverWait(driver, 2).until(
                        EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
                    )
                    button.click()
                    logger.info(f"Clicked cookie consent button: {selector}")
                    time.sleep(1)  # Wait for dialog to close
                    break
                except TimeoutException:
                    continue
                    
        except Exception as e:
            logger.debug(f"No cookie consent found or error handling it: {e}")

    def close(self):
        """Close the browser driver."""
        if self.driver:
            self.driver.quit()
            self.driver = None

    def __del__(self):
        """Cleanup resources."""
        self.close()
