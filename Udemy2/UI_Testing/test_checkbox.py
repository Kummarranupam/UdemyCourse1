import time
from playwright.sync_api import Page, expect


def test_handlecheckbox(page: Page):
    page.goto("https://www.bing.com/account/general?ru")
    expect(page.get_by_role("checkbox", name="Search suggestions")).to_be_checked()
    page.get_by_role("checkbox", name="Search suggestions").uncheck()
    time.sleep(2)
    expect(page.get_by_role("checkbox", name="Search suggestions")).not_to_be_checked()
    time.sleep(2)
    page.get_by_role("checkbox", name="Search suggestions").check()
    expect(page.get_by_role("checkbox", name="Search suggestions")).to_be_checked()
    time.sleep(2)