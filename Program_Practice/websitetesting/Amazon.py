
from playwright.sync_api import sync_playwright

AMAZON_URL = "https://www.amazon.in/"

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context(viewport={"width": 1366, "height": 768})
        page = context.new_page()

        # 1) Go to Amazon India
        page.goto(AMAZON_URL, wait_until="domcontentloaded")

        # Optional: close location or cookie banners if they appear
        for sel in ["text=Accept Cookies", "button:has-text('Not now')", "a:has-text('Not now')"]:
            try:
                page.locator(sel).click(timeout=2000)
            except:
                pass

        # 2) Hover on "Hello, sign in Account & Lists"
        page.locator("#nav-link-accountList").hover()

        # 3) Click "Sign in" from the flyout
        flyout_sign_in = page.locator("#nav-flyout-ya-signin a, #nav-flyout-ya-signin .nav-action-signin-button, #nav-flyout-ya-signin .nav-action-inner")
        if flyout_sign_in.count() > 0:
            flyout_sign_in.first.click()
        else:
            page.get_by_role("link", name="Sign in").first.click()

        # 4) Wait for the sign-in page
        page.wait_for_url("**/ap/signin**", timeout=15000)
        page.get_by_role("heading", name="Amazon Sign In").wait_for(timeout=15000)

        print("Landed on Amazon Sign-In page successfully.")
        page.wait_for_timeout(2000)
        browser.close()

if __name__ == "__main__":
    run()
