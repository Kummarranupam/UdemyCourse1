from playwright.sync_api import Page, expect
import time
#to handle the alert only
def test_handlealert2(page:Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.on("dialog", lambda dialog: dialog.accept("Anupam")) # dialog.dismiss()
    page.get_by_role("button",name="Click for JS Prompt").click()
    time.sleep(2)
    print(page.locator("#result").inner_text())
    #expect(page.locator("#result")).to_have_text("You entered: Anupam")
    