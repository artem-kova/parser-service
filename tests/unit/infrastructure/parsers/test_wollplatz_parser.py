import pytest
from infrastructure.parsers.html_parser import WollplatzParser
from domain.wool_ball import WoolBall


SAMPLE_HTML = """
<html>
    <body>
        <span class="product-price" itemprop="price" content="3.75">
            <span class="product-price-currency">€ </span>
            <span class="product-price-amount">3,75</span>
        </span>
        <button id="ContentPlaceHolder1_btnAddToCart" type="button">Add</button>
        <table>
            <tr><td>Nadelstärke</td><td>4 mm</td></tr>
            <tr><td>Zusammenstellung</td><td>75% Wolle, 25% Polyamid</td></tr>
        </table>
    </body>
</html>
"""


@pytest.fixture
def brand_name():
    return "Drops", "Baby Merino Mix"


class TestWollplatzParser:
    def test_parse_product_page_full(self, brand_name):
        brand, name = brand_name
        wool_ball = WollplatzParser.parse_product_page(SAMPLE_HTML, brand, name)

        assert isinstance(wool_ball, WoolBall)
        assert wool_ball.brand == brand
        assert wool_ball.name == name
        assert wool_ball.price == 3.75
        assert wool_ball.availability is True
        assert wool_ball.needle_size == "4 mm"
        assert wool_ball.composition == "75% Wolle, 25% Polyamid"

    def test_parse_product_page_missing_elements(self, brand_name):
        brand, name = brand_name
        # Minimal HTML without price, availability, needle size, composition
        html = "<html><body></body></html>"
        wool_ball = WollplatzParser.parse_product_page(html, brand, name)

        assert wool_ball.price is None
        assert wool_ball.availability is False
        assert wool_ball.needle_size is None
        assert wool_ball.composition is None
