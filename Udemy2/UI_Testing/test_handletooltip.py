import time

from playwright.sync_api import Page

def test_handleframe(page:Page):
    page.goto("https://jqueryui.com/tooltip/")
    #frame1 = page.frame_locator(".demo-frame")
    #right click on the frame link from DOM and paste in url
    frame1 = page.frame(url = "https://jqueryui.com/resources/demos/tooltip/default.html")
    tooltipmessage =frame1.locator("#age").get_attribute("title")
    print(tooltipmessage)
    time.sleep(5)