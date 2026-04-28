from playwright.sync_api import Playwright

import time

def test_handleNewWindow(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://homeloans.hdfc.bank.in/")
    page.wait_for_load_state("load")
    #page.get_by_role("link", name="Blogs").first.click()
    page.get_by_text("Blogs").first.click()
    page.wait_for_timeout(5000)
    allpages = context.pages
    print("Total number of pages: ", len(allpages))
    childpage = allpages[1]
    print("Child page tittle is : ", childpage.title)
    print("Child page url is : ", childpage.url)
    childpage.locator("#close-disclaimer").click()
    page.wait_for_timeout(5000)

    context.close()
    browser.close()


