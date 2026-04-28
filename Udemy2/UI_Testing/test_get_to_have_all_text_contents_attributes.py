import time

from playwright.sync_api import Page, expect


def test_textbutton(page: Page):

    page.goto("https://www.makemytrip.com/", timeout=60000)
    if page.locator(".commonModal__close").is_visible():
        page.locator(".commonModal__close").click()


    value = page.locator("//button").all_text_contents()
    print("All the buttons available are:", value)
    time.sleep(2)


