import time

from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")
    #page.get_by_role("textbox", name="Username").fill("standard_user")
    page.locator("#user-name").clear()
    value = page.locator("#user-name").get_attribute("placeholder")
    print("The placeholder value is:", value)
    time.sleep(2)
    expect(page.locator("#user-name")).to_have_attribute("placeholder", "Username")
    time.sleep(2)