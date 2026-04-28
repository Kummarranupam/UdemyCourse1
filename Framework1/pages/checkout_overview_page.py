from playwright.sync_api import Page

class Checkout_Overview_Page:
    def __init__(self, page:Page):
        self.page = page
        #self.title_of_page = page.locator(".title")
        #self.cart_quantity= page.locator(".cart_quantity")
        #self.product_description = page.locator(".cart_item_label")
        self.finish_button = page.get_by_role("button", name="Finish")
        self.back_home_button = page.get_by_role("button", name="Back Home")

    #def checkout_overview_page_details(self):
        #self.title_of_page.inner_text()
        #self.cart_quantity.text_content()
        #self.product_description.text_content()


    def click_place_order(self):
        self.finish_button.click()

        self.back_home_button.click()