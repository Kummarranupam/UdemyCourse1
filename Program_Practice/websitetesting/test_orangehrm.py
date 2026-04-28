from playwright.sync_api import Page, expect


def test_orangehrm(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    #logotext = page.get_by_alt_text("company-branding")

    #to print the page heading-login
    page_heading = page.locator("h5")
    heading_text = page_heading.text_content()
    print("The page heading is : ",heading_text)

    #to login the application
    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.get_by_role("button",name = 'Login').click()
    page.wait_for_timeout(5000)
    dash = page.locator("h6")
    dashtext = dash.text_content()
    print("The dash text is : ",dashtext)

    name = page.locator(".oxd-userdropdown-name")
    username=name.text_content()
    print("The username is : ",username)




