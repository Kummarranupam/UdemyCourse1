from playwright.sync_api import Playwright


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
    for page in allpages:
        print("Page url is : ", page.url)
        if 'Blogs' in page.title():
            page.locator("#close-disclaimer").click()
            break
    page.wait_for_timeout(5000)

    context.close()
    browser.close()
