import os
from dataclasses import dataclass
from typing import Dict


# @dataclass
class SeleniumHttpClientConfig:
    timeout: int = int(os.environ.get("HTTP_TIMEOUT", "10"))
    headless: bool = os.environ.get("HEADLESS", "True").lower() == 'true'

@dataclass
class Config:
    http_client: SeleniumHttpClientConfig = SeleniumHttpClientConfig()