import time

from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://www.salesforce.com/products/free-trial/developer/")
    page.get_by_label("First name").fill("John")
    page.get_by_label("Last name").fill("Doe")
    page.get_by_label("Job title").fill("QA Engineer")
    time.sleep(3)