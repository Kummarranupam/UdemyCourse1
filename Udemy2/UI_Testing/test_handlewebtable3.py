from playwright.sync_api import Page
import time

def test_handlewebtable3(page:Page):
    page.goto("https://www.w3schools.com/html/html_tables.asp")

    tablerows = page.locator("#customers ").get_by_role("row")
    rowcounts = tablerows.count()
    print("Total number of rows : ", rowcounts)
    for i in range(1,rowcounts):
        col1 = tablerows.nth(i).locator('//td[1]').inner_text()
        col2 = tablerows.nth(i).locator('//td[2]').inner_text()
        print("The column values rowise are :",  col1,"   " , col2)
