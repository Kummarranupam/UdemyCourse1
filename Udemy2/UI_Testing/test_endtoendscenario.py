import time

from playwright.sync_api import Page


def test_endtoend_scenario(page):
    page.goto("https://www.saucedemo.com/")
    #Step-1 login to the sauce application
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    #Step-2 add the product to the cart
    page.get_by_role("button", name="Add to cart").first.click()
    time.sleep(3)
    page.locator(".shopping_cart_link").click()
    page.get_by_role("button", name="Checkout").click()
    #Step-3 fill the details and click on continue
    page.get_by_placeholder("First Name").fill("John")
    page.get_by_placeholder("Last Name").fill("Doe")
    page.get_by_placeholder("Zip/Postal Code").fill("12345")
    page.get_by_role("button",name="continue").click()
    #Step-4 click on finish and validate the order completion
    page.get_by_role("button",name="finish").click()
    assert page.get_by_text("Thank you for your order!").is_visible() == True
    #Step 5 Click on Back to Home button
    page.get_by_role("button", name="Back Home").click()
    assert page.url == "https://www.saucedemo.com/inventory.html"
    #Step 6 click on menu button and click on logout
    page.get_by_role("button", name="Open Menu").click()
    page.locator("#logout_sidebar_link").click()
    assert page.url == "https://www.saucedemo.com/"
