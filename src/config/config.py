import os
from dataclasses import dataclass
from typing import Dict


# @dataclass
# class HttpClientConfig:
#     timeout: int = int(os.environ.get("HTTP_TIMEOUT", "10"))
#     headers: dict = None
    
#     def __post_init__(self):
#         if self.headers is None:
#             self.headers = DEFAULT_HEADERS.copy()

@dataclass
class Config:
    # http_client: HttpClientConfig = HttpClientConfig()
    pass