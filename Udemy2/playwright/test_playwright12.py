import time

from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")
    page.locator('//html/body/div/div/div[2]/div[1]/div/div/form/div[1]/input').fill("standard_user")
    page.locator("//input[@id='password']").fill("sauce")
    page.locator("//input[@data-test='login-button' and @name = 'login-button']").click()
    time.sleep(3)
