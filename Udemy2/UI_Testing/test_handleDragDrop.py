import time

from playwright.sync_api import Page

def test_handleDragDrop(page:Page):

    page.goto("https://jqueryui.com/droppable/")
    frame1 = page.frame_locator(".demo-frame")


    #Approach-1
    #frame1.locator("#draggable").drag_to(frame1.locator("#droppable"))
    # sourceelement = frame1.locator("#draggable")
    # destinationelement = frame1.locator("#droppable")
    # sourceelement.drag_to(destinationelement)
    # time.sleep(2)

    #Approach-2
    frame1.locator("#draggable").hover()
    page.mouse.down()
    frame1.locator("#droppable").hover()
    page.mouse.up()
    time.sleep(2)

