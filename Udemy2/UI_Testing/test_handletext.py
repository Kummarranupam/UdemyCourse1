import time

from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")
    #page.get_by_role("textbox", name="Username").fill("standard_user")
    page.locator("#user-name").clear()
    page.locator("#user-name").fill("standard_user")
    time.sleep(3)
    #page.get_by_role("textbox", name="Password").fill("secret_sauce")
    #page.locator("#password").fill("secret_sauce")
    page.locator("//input[@placeholder ='Password']").fill("secret_sauce")
    time.sleep(3)
    #page.get_by_role("button", name="Login").click()
    page.locator("#login-button").click()
    time.sleep(3)
