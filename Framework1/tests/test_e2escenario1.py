
from pages.login_page import Login_Page
from pages.home_page import Home_Page
from pages.cart_page import Cart_Page
from pages.checkout_info_page import Checkout_Info_Page
from pages.checkout_overview_page import Checkout_Overview_Page


def test_firstscript(page):
    loginpage=Login_Page(page)
    homepage=Home_Page(page)
    cartpage=Cart_Page(page)
    checkoutinfopage=Checkout_Info_Page(page)
    checkoutoverviewpage=Checkout_Overview_Page(page)

    loginpage.login_application("standard_user","secret_sauce")
    homepage.add_first_product_to_cart()
    cartpage.click_checkout_button()
    checkoutinfopage.fill_checkout_information("Anupam","kumar","34")
    checkoutoverviewpage.click_place_order()

