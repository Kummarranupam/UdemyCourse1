import time

from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://www.bing.com/")
    page.get_by_alt_text("© News18").click()
    time.sleep(3)