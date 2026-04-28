from playwright.sync_api import Page, expect
import time

def test_handlewait(page:Page):
    page.goto("https://www.amazon.com/")
    page.wait_for_timeout(10000)
    #page.screenshot(path="Screenshot/screenshot.png")#this will always relace the screenshot
    #page.screenshot(path="Screenshot/screenshot.png", full_page=True)
    page.locator("#nav-search-submit-button").screenshot(path="Screenshot/screenshot.png")