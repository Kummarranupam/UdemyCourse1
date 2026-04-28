import re
from playwright.sync_api import Page, expect


def test_locators(page:Page):
    page.goto("https://www.nopcommerce.com/en")
    page.wait_for_timeout(5000)

    logo=page.get_by_alt_text("nopCommerce")
    print("logo is displayed")
    expect(logo).to_be_visible()

    text = page.get_by_text("Free and open-source eCommerce platform")
    text1 = page.get_by_text("Free and open-source eCommerce ")
    text2 = page.get_by_text((re.compile(".*Free and open-source.*")))
    print("test is displayed")
    expect(text).to_be_visible()

    page.goto("https://www.nopcommerce.com/en/register?returnUrl=%2Fen")
    role=page.get_by_role("heading", name="Register")
    print("Heading is displayed")
    expect(role).to_be_visible()

    page.get_by_label("First name: ").fill("Anupam")
    page.get_by_label("Last name:").fill("Kumar")
    page.get_by_label("Email:").fill("anupamk842@gmail.com")


    page.get_by_placeholder("")
    page.close()
