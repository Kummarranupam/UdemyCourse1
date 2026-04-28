import time

from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://jqueryui.com/")
    #page.get_by_title("jQuery UI").first.click()
    page.get_by_title("jQuery UI").nth(0).click()
    time.sleep(3)
