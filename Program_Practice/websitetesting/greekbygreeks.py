from playwright.sync_api import Page

def test_greeksforgreeks(page:Page):
    page.goto("https://www.greeksforgreeks.com/")
    page.wait_for_timeout(3000)
    page.locator(".class"="headerMainList")
