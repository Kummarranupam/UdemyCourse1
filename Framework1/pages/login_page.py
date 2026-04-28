''' As part of constructor we will be creating page locators
whenever we create any object to this class Loginpage constructor will be called automatically.
hence all locators will be loaded
since we are defining the page specific locators hence in the constructor we will need to pass
the page '''


from playwright.sync_api import Page
from utilities.configreader import readConfig

class Login_Page:
    def __init__(self,page:Page):
        self.page = page
        self.username_textbox = page.get_by_placeholder("Username")
        self.password_textbox = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")


    def login_application(self,username,password):
        self.username_textbox.fill(username)
        self.password_textbox.fill(password)
        self.login_button.click()
        dashboard_url=readConfig("basic info", "dashboard_url")
        self.page.wait_for_url(dashboard_url)

