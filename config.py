"""Central configuration for the Web Scraper App """

BASE_URL = "https://books.toscrape.com/"
REQUEST_TIMEOUT = 15
REQUEST_DELAY_SECONDS = 1.0

# Identify the educational scraper politely when making HTTP requests
USER_AGENT = (
    "WebContentExtractor/1.0"
    "(learning Python Web Scraping)"
)