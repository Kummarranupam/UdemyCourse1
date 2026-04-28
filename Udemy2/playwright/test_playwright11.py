import time

from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")
    page.locator("#user-name").fill("standard_user")
    #page.locator("input#user-name").fill("standard_user")
    #page.locator("#password").fill("standard_user")
    #page.locator("input#password").fill("sauce")
    #page.locator("[data-test='password']").fill("sauce")
    page.locator("[data-test=\'password\']").fill("sauce")
    page.locator(".submit-button[data-test='login-button']").click()
    time.sleep(3)