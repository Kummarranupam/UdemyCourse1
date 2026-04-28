import time
from playwright.sync_api import Page, expect


def test_handlecheckbox(page: Page):
    page.goto("https://www.bing.com/account/general?ru")


    page.locator("#adlt_set_strict").check()

    time.sleep(3)
    expect(page.locator("#adlt_set_strict").check())
    page.locator("#adlt_set_moderate").check()
    time.sleep(3)
    page.locator("#adlt_set_off").check()
    time.sleep(3)

    # page.get_by_role("radio", name="Strict").check()
    # time.sleep(3)
    # page.get_by_role("radio", name="Moderate").check()
    # time.sleep(3)
    # page.get_by_role("radio", name="Off").first.check()
    # time.sleep(3)

    # page.get_by_label("Strict").check()
    # time.sleep(3)
    # page.get_by_label("Moderate").check()
    # time.sleep(3)
    # page.get_by_label("Off").first.check()
    # time.sleep(3)