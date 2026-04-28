import time


from playwright.sync_api import Page

def test_handlemulticheckbox(page: Page):
    page.goto("https://www.bing.com/account/general?ru")
    #page.evaluate("window.maximize()")
    checkboxes = page.get_by_role("checkbox")
    checkcount = checkboxes.count()
    print("Total number of checkboxes: ", checkcount)

    for i in range(3):
        checkboxes.nth(i).uncheck()
        time.sleep(2)

