from playwright.sync_api import Page

class Cart_Page:
    def __init__(self, page):
        self.page = page
        self.checkout_button= page.get_by_role("button", name="Checkout")


    def click_checkout_button(self):
        self.checkout_button.click()