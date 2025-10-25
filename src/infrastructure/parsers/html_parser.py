from bs4 import BeautifulSoup
from domain.wool_ball import WoolBall
from infrastructure.parsers.interfaces import WoolBallParser


class WollplatzParser(WoolBallParser):
    """Parse Wollplatz product pages and extract WoolBall data."""

    @staticmethod
    def parse_product_page(html: str, brand: str, name: str) -> WoolBall:
        soup = BeautifulSoup(html, "html.parser")

        # Extract price
        price = None
        price_tag = soup.select_one("span.product-price[itemprop='price']")
        if price_tag and price_tag.has_attr("content"):
            try:
                price = float(price_tag["content"])
            except (ValueError, TypeError):
                price = None

        # Extract availability
        availability_button = soup.select_one("#ContentPlaceHolder1_btnAddToCart")
        availability = bool(availability_button)

        # Extract needle size
        needle_size = None
        try:
            needle_td = soup.find("td", string="Nadelstärke")
            if needle_td:
                value_td = needle_td.find_next_sibling("td")
                if value_td:
                    needle_size = value_td.get_text(strip=True)
        except Exception:
            needle_size = None

        # Extract composition
        composition = None
        try:
            comp_td = soup.find("td", string="Zusammenstellung")
            if comp_td:
                value_td = comp_td.find_next_sibling("td")
                if value_td:
                    composition = value_td.get_text(strip=True)  # "75% Wolle, 25% Polyamid"
        except Exception:
            composition = None

        return WoolBall(
            brand=brand,
            name=name,
            price=price,
            availability=availability,
            needle_size=needle_size,
            composition=composition
        )
