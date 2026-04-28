import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def browser():
    print("Starting the Browser")
    playwright = sync_playwright() .start()
    browser = playwright.chromium.launch(headless=True)
    yield browser
    print("Stopping the Browser")
    browser.close()
    playwright.stop()

