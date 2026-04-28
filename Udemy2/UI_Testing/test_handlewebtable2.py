from playwright.sync_api import Page
import time

def test_handlewebtable2(page:Page):
    page.goto("https://www.w3schools.com/html/html_tables.asp")

    tablerows = page.locator("#customers ").get_by_role("row")
    value1 = tablerows.nth(1).locator('//td[2]').inner_text()
    value2 = tablerows.nth(4).locator('//td[2]').inner_text()
    print(value1)
    print(value2)