"""Typed Gab client for the Crawlora hosted API."""

from .platform import GabClient, AsyncGabClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = GabClient
AsyncClient = AsyncGabClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Gab'
PLATFORM = 'gab'
CONTRACT_REVISION = 'sha256:877e9bc064cec16521c1ce310780a956bbb8907c5c59ef87523fcf47da7f02bc'

__all__ = [
    "GabClient", "AsyncGabClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
