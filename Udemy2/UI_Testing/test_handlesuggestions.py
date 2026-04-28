from playwright.sync_api import Page, expect
import time

def test_handlesuggestions(page:Page):
    page.goto("https://www.bing.com/")
    page.locator("#sb_form_q").type("Playwright")
    time.sleep(2)
    suggestions = page.locator(".sa_tm sa_mlti_line").inner_text()
    print(suggestions)
