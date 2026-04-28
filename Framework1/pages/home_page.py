from playwright.sync_api import Page

class Home_Page():
    def __init__(self,page:Page):
        self.page = page
        self.add_to_cart_button = page.get_by_role("button", name="Add to cart")
        self.shopping_cart_icon = page.locator(".shopping_cart_link")
        self.side_menu = page.get_by_role("button", name="Open Menu")
        self.logout_button = page.locator("#logout_sidebar_link")


    def add_first_product_to_cart(self):
        self.add_to_cart_button.first.click()
        self.shopping_cart_icon.click()


    def logout_from_application(self):
        self.side_menu.click()
        self.logout_button.click()
