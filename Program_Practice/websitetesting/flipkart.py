from playwright.sync_api import Page

def test_flipkart(page:Page):
    page.goto("https://www.flipkart.com/")
    page.get_by_role("link", name="Login", exact=True).click(timeout=3000)
    #except PlaywrightTimeoutError:
        # Fallbacks in case the header structure changes
        #clicked = False
        # for locator in [
        #     page.get_by_text("Login", exact=True),
        #     page.locator("a:has-text('Login')"),
        #     page.locator("text=Login").first,
        #     page.locator("xpath=//a[normalize-space()='Login']"),
        #     page.locator("xpath=//span[normalize-space()='Login']/ancestor::a[1]"),
        # ]:

