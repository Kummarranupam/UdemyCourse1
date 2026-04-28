import time

from playwright.sync_api import Page, expect


def test_textbutton(page: Page):
    #page.goto("https://www.makemytrip.com/", wait_until="domcontentloaded")
    page.goto("https://www.makemytrip.com/", timeout=60000)
    #page.wait_for_load_state("domcontentloaded") # Wait for the page to load completely

    #page.locator(".commonModal__close").click()

    # with page.expect_navigation():
    #     page.get_by_role("button", name="Flight Tracker").click()
    if page.locator(".commonModal__close").is_visible():
        page.locator(".commonModal__close").click()
    #
    #      Close modal if it appears
    # try:
    #     page.locator(".commonModal__close").click(timeout=5000)
    # except:
    #     pass  # Modal didn't appear


    #value=page.get_by_role("button", name="Flight Tracker").inner_text()
    #print("The text is:",value)
    time.sleep(2)
