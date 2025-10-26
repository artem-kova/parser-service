import csv
import os


from pathlib import Path
from domain.wool_ball import WoolBall
import logging

logger = logging.getLogger(__name__)


class WoolRepository:
    """Repository for managing WoolBall data persistence."""
    
    def __init__(self, data_dir: str = "./data/"):
        self.data_dir = Path(data_dir)
        os.makedirs(self.data_dir, exist_ok=True)
    
    def save(self, wool_ball: WoolBall) -> None:
        """Save a WoolBall to a CSV file repository."""
        csv_path = os.path.join(self.data_dir, "wool_balls.csv")
        fieldnames = ["brand", "name", "price", "availability", "needle_size", "composition"]
        try:
            file_exists = os.path.exists(csv_path)
            # If file does not exist, create with header
            if not file_exists:
                with open(csv_path, mode='w', newline='', encoding='utf-8') as f:
                    writer = csv.DictWriter(f, fieldnames=fieldnames)
                    writer.writeheader()
            # Append the wool_ball row
            with open(csv_path, mode='a', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writerow({
                    "brand": wool_ball.brand,
                    "name": wool_ball.name,
                    "price": wool_ball.price,
                    "availability": wool_ball.availability,
                    "needle_size": wool_ball.needle_size,
                    "composition": wool_ball.composition
                })
            logger.info(f"Saved wool ball: {wool_ball.brand} {wool_ball.name}")
        except Exception as e:
            logger.error(f"Failed to save wool ball {wool_ball.brand} {wool_ball.name}: {e}")
            raise
    
    # TODO After implementing DB - add repository commands
    def get_by_brand(self, brand: str):
        pass
