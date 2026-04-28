import time
from tabnanny import check

from playwright.sync_api import Page

def test_handlechildframe(page:Page):
    page.goto("https://ui.vision/demo/webtest/frames/")
    time.sleep(2)

    frame1 = page.frame(url = 'https://ui.vision/demo/webtest/frames/frame_1.html')
    frame1.locator("//input[@name='mytext1']").fill('Hello')

    frame3 = page.frame(url='https://ui.vision/demo/webtest/frames/frame_3.html')
    frame3.locator("//input[@name='mytext3']").fill('Hello three')
    frame3full = frame3.child_frames
    frame3full[0].locator("//*[@id='i6']/div[3]/div").check()
    time.sleep(5)

