import time

from playwright.sync_api import Page




def test_Authloginp(page):
    page.locator("#user-name").fill("admin")
    page.locator("#password").fill("admin")
    #page.locator("#login").click()
    time.sleep(4)
