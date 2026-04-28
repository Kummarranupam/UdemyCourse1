from playwright.sync_api import Page, expect
import time

def test_handlewait(page:Page):
    page.goto("https://www.saucedemo.com/")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()
    page.wait_for_url("https://www.saucedemo.com/inventory.html6966")
    # page.wait_for_load_state("domcontentloaded")
    #page.wait_for_load_state("load")
    # page.wait_for_load_state("networkidle")
    #page.wait_for_event("load")
    print(page.title())
