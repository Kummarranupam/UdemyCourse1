from playwright.sync_api import Playwright, sync_playwright

def cross_browser(playwright:Playwright):
    for browser_type in ["chromium","firefox","webkit"]:
        browser = playwright[browser_type].launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.google.com/")
        print(f" The Tittle of the page {browser_type} : {page.title()}")
        browser.close()

with sync_playwright() as playwright:
    cross_browser(playwright)