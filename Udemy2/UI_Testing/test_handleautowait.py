from email.policy import default

from playwright.sync_api import Page, expect
import time

def test_handlewait(page:Page):
    page.goto("https://uitestingplayground.com/ajax")
    page.set_default_timeout(4000)
    page.locator("#ajaxButton").click()
    page.wait_for_timeout(16000)
    page.wait_for_selector(".bg-success")
    page.locator(".bg-success").wait_for(state="attached"/"deattached"/"disabled"/"visible")
    page.locator(".bg-success").click()
    message = page.locator(".bg-success").inner_text()
    print(message)
    time.sleep(2)
