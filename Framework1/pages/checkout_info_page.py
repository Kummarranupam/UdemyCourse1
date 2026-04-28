from playwright.sync_api import Page

class Checkout_Info_Page:
    def __init__(self, page:Page):
        self.page = Page
        self.firstname = page.get_by_placeholder("First Name")
        self.lastname = page.get_by_placeholder("Last Name")
        self.zipcode = page.get_by_placeholder("Zip/Postal Code")
        self.continue_button = page.get_by_role("button",name="continue")


    def fill_checkout_information(self,firstname:str,lastname:str,zipcode:str):
        self.firstname.fill(firstname)
        self.lastname.fill(lastname)
        self.zipcode.fill(zipcode)
        self.continue_button.click()

