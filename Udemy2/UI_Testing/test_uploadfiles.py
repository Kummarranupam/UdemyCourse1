from playwright.sync_api import Page, expect
import time

def test_uploadfiles(page:Page):
    page.goto("https://the-internet.herokuapp.com/upload")
    time.sleep(2)
    file1 = "C:/Users/DL424LF/PycharmProjects/Udemy2/UI_Testing/file1" #absolute path
    page.locator("#file-upload").set_input_files("file1")
    time.sleep(2)
    page.locator("#file-upload").set_input_files([])
    time.sleep(2)
    #page.locator("#file-submit").click()
    #time.sleep(2)
