import time

from playwright.sync_api import Page

def test_handledatepicker(page:Page):
    page.goto("https://jqueryui.com/datepicker/")
    frame1 = page.frame_locator(".demo-frame")

    #Approach-1
    #frame1.locator("#datepicker").fill("10/10/2024")

    #Approach-2
    #frame1.locator("#datepicker").click()
    #to click on current month date
    #frame1.get_by_text("25").click()
    # to click on next month date
    #frame1.locator(".ui-icon-circle-triangle-e").click()
    #frame1.get_by_text("15").click()

    #Approach-3 to select next day
    frame1.locator("#datepicker").click()
    frame1.locator("(//td[@class = ' ui-datepicker-days-cell-over  ui-datepicker-today']//following::td)[1]").click()


    time.sleep(2)