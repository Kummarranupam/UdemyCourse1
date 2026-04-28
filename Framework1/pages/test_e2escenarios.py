from playwright.sync_api import Page


from .login_page import Login_Page
from .home_page import Home_Page
from .cart_page import Cart_Page
from .checkout_info_page import Checkout_Info_Page
from .checkout_overview_page import Checkout_Overview_Page



def test_loginscenario1(page:Page):
    page.goto("https://www.saucedemo.com/")
    logintopage = Login_Page(page)
    logintopage.login_application("standard_user","secret_sauce")
    assert page.url == "https://www.saucedemo.com/inventory.html"


    homepage = Home_Page(page)
    homepage.add_first_product_to_cart()
    page.wait_for_timeout(3000)

    cartpage = Cart_Page(page)
    cartpage.click_checkout_button()
    page.wait_for_timeout(3000)

    checkout_info = Checkout_Info_Page(page)
    checkout_info.fill_checkout_information("Anupam","Kumar","12345")
    page.wait_for_timeout(3000)

    checkout_overview_page_text= Checkout_Overview_Page(page)

    checkout_overview_page_text.click_place_order()
    page.wait_for_timeout(3000)

    homepage.logout_from_application()
    page.wait_for_timeout(3000)

