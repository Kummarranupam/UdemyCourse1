import time

from playwright.sync_api import Page

def click_dropdown(page: Page):
    page.goto("https://getbootstrap.com/docs/5.3/components/dropdowns/")

    page.locator("(//button[@class ='btn btn-secondary dropdown-toggle'])[1]").click()
    time.sleep(2)
    page.get_by_text("Another action").click()
    time.sleep(2)
    