"""Typed Threads client for the Crawlora hosted API."""

from .platform import ThreadsClient, AsyncThreadsClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = ThreadsClient
AsyncClient = AsyncThreadsClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Threads'
PLATFORM = 'threads'
CONTRACT_REVISION = 'sha256:5a0b3e63712f5a2d9b15f80f081dcd2372e104a5f22f4f2a4b6b938dc86ec713'

__all__ = [
    "ThreadsClient", "AsyncThreadsClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
