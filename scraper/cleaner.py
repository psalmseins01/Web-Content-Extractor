"""Small, reusable functions for normalizing scraped values"""

import re
from urllib.parse import urljoin


def clean_text(value) -> str:
    """Convert a value to clean text and collapse repeated whitespaces"""
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()

def clean_price(price_text) -> float:
    """Covert a displayed price such as '£51.77'into a number
    """
    cleaned = clean_text(price_text)
    numeric = re.sub(r"[^0-9.]", "", cleaned)

    # Reject empty or a malformed values rather than silently stroring zeros
    if not numeric or numeric.count(".") > 1:
        raise ValueError(f"Invalid price: {price_text!r}")

    try:
        price = float(numeric)
    except ValueError as exc:
        raise ValueError(f"Invalid price: {price_text!r}") from exc

    if price < 0:
        raise ValueError("Price can not be negative.")
    
    return round(price, 2)

def make_absolute_url(base_url: str, relative_url: str) -> str:
    """Resolve a relative link against the page that contains it"""
    return urljoin(base_url, relative_url)