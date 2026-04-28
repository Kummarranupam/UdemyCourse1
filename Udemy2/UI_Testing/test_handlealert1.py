from playwright.sync_api import Page
import time
#to handle the alert only
def test_handlewebtable3(page:Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.on("dialog", lambda dialog: dialog.accept()) # dialog.dismiss()
    page.get_by_role("button",name="Click for JS Alert").click()

    time.sleep(2)


from playwright.sync_api import Page
import time


def test_handlewebtable3(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    # Define a handler to capture and print the alert message
    def handle_dialog(dialog):
        print(f"Alert Message: {dialog.message}")
        dialog.accept()

    page.on("dialog", handle_dialog)
    page.get_by_role("button", name="Click for JS Alert").click()

    time.sleep(2)




# from playwright.sync_api import Page

def test_print_alert_message(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    # Capture and print alert message
    def handle_dialog(dialog):
        print("Alert message:", dialog.message)
        dialog.accept()

    page.on("dialog", handle_dialog)

    page.get_by_role("button", name="Click for JS Alert").click()
