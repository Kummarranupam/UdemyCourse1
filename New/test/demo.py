import playwright
from playwright.sync_api import sync_playwright

with playwright.sync_api as p:

    browser = p.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.google.co.in")
    page.locator(".truncate").fill("Facebook")
    page.locator(".LC20lb MBeuO DKV0Md").click()
    page.get_by_text("Email address or mobile number").fill("anupamkumar")
