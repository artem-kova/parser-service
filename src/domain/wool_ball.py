from dataclasses import dataclass
from locale import currency

from config.constants import ALLOWED_WOOL_BALL_PRODUCTS
from validation.errors import ValidationError


@dataclass
class WoolBall:
    brand: str
    name: str
    # TODO: would be good to add currency in the next iteration
    # currency: str | None = None
    price: float | None = None
    availability: bool | None = None
    # Keeping str, as we need to keep mm, consider add a new field
    needle_size: str | None = None
    # For simplicity keeping str, consider different dtype
    composition: list | None = None

    # TODO validatio dtypes as @dataclass is not enforcing by defauld
    def __post_init__(self):
        if not self._valid_wool_product():
            raise ValidationError(
                f"Unknown wool product: {self.brand} {self.name}"
                )

    def _valid_wool_product(self) -> bool:
        brand_exists = self.brand in ALLOWED_WOOL_BALL_PRODUCTS
        product_allowed = self.name in ALLOWED_WOOL_BALL_PRODUCTS.get(self.brand, [])

        return brand_exists and product_allowed
