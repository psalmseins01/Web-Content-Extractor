"""HTTP retriever functions used by the Web Content Extractor"""
import time
import requests

from config import (
    REQUEST_TIMEOUT, REQUEST_DELAY_SECONDS,
    USER_AGENT
)

# Reuse one Session so connection settings and HTTP keep-alive can be reused
_SESSION = requests.Session()
_SESSION.headers.update({"User-Agent": USER_AGENT})

def fetch_page(url: str) -> str:
    """Fetch a page and return it's HTML

    Raises:
        requests.RequestException: For network errors, timeouts or HTTP errors.
    """
    response = _SESSION.get(url, timeout=REQUEST_TIMEOUT)
    # Convert unsuccessful HTTP responses (for example 404 or 500) into errors
    response.raise_for_status()

    #Be considerate to the demonstration website between successful requests.
    if REQUEST_DELAY_SECONDS > 0:
        time.sleep(REQUEST_DELAY_SECONDS)
    return response.text

