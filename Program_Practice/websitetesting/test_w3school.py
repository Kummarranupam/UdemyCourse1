from playwright.sync_api import Page
import time

def test_handlewebtable1(page:Page):
    page.goto("https://www.w3schools.com/html/html_tables.asp/")
    time.sleep(2)
    custtable = page.locator("#customers tr:nth-child(4) td:nth-child(2)").inner_text()
    print(custtable)
    time.sleep(2)