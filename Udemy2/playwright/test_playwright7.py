import time

from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://www.salesforce.com/products/free-trial/developer/")
    page.get_by_text("Sign me up").click()
    time.sleep(3)
