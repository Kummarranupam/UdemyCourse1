import time

from playwright.sync_api import Page

def test_sauce_checkout_overview(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    time.sleep(3)
    page.get_by_role("button", name="Add to cart").first.click()
    time.sleep(3)
    page.locator(".shopping_cart_link").click()
    page.get_by_role("button", name="Checkout").click()
    time.sleep(3)
    page.get_by_placeholder("First Name").fill("John")
    page.get_by_placeholder("Last Name").fill("Doe")
    page.get_by_placeholder("Zip/Postal Code").fill("12345")
    time.sleep(3)
    page.get_by_role("button", name="continue").click()
    time.sleep(3)
    print(page.locator(".title").inner_text())
    print(page.locator(".cart_quantity").text_content())
    print(page.locator(".cart_item_label").inner_text())
    time.sleep(3)
    page.get_by_role("button", name="finish").click()
    time.sleep(3)