import time

from playwright.sync_api import Page

def test_mousehover(page:Page):
    page.goto("https://www.emirates.com/in/english/")
    time.sleep(2)
    page.get_by_role("button", name="Accept").click()
    time.sleep(2)
    page.get_by_role("button", name="Book").click()
    time.sleep(5)
    page.get_by_role("tab", name="About booking online").hover()
    time.sleep(2)
