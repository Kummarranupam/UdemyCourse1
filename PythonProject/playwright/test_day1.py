from playwright.sync_api import Page, expect


def test_verifyurl(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    expect(page).to_have_url("https://testautomationpractice.blogspot.com/")
