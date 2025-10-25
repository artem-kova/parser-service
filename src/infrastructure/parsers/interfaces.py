from abc import ABC, abstractmethod
from domain.wool_ball import WoolBall


class WoolBallParser(ABC):
    @abstractmethod
    def parse_product_page(self, html: str, brand: str, name: str) -> WoolBall:
        pass
