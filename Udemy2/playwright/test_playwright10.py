import time

from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://www.emirates.com/in/english/book/")
    page.get_by_test_id("combobox_Departure airport").click()
    page.locator('[data-testid="combobox_Departure airport"] input').fill("Bengaluru (BLR)")
    time.sleep(3)