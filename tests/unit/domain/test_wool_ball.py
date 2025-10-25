import dataclasses
import pytest

from domain.wool_ball import WoolBall
from validation.errors import ValidationError
from config.constants import ALLOWED_WOOL_BALL_PRODUCTS


@pytest.fixture
def valid_woolball_data():
    # Pick a valid brand and name from ALLOWED_WOOL_BALL_PRODUCTS
    brand = next(iter(ALLOWED_WOOL_BALL_PRODUCTS))
    name = ALLOWED_WOOL_BALL_PRODUCTS[brand][0]
    return {
        "brand": brand,
        "name": name,
        "price": 10.0,
        "availability": True,
        "needle_size": 3.5,
        "composition": {"fiber": "cotton"},
    }


class TestWoolBall:
    def test_woolball_creation_success(self, valid_woolball_data):
        wb = WoolBall(**valid_woolball_data)
        assert dataclasses.asdict(wb) == valid_woolball_data

    def test_woolball_creation_with_no_price(self, valid_woolball_data):
        valid_woolball_data["price"] = None
        wb = WoolBall(**valid_woolball_data)
        assert dataclasses.asdict(wb) == valid_woolball_data

    @pytest.mark.parametrize(
        "field,value",
        [
            ("brand", "InvalidBrand"),
            ("name", "Invalid Product"),
        ],
    )
    def test_woolball_invalid_fields(self, valid_woolball_data, field, value):
        valid_woolball_data[field] = value
        with pytest.raises(ValidationError) as exc_info:
            WoolBall(**valid_woolball_data)
        assert "Unknown wool product" in str(exc_info.value)
