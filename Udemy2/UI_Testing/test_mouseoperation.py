from turtle import position

from playwright.sync_api import Page
import time




def test_mouseoperation(page:Page, y=None):
    page.goto("https://www.saucedemo.com/")
    page.locator("#login-button").dblclick()
    time.sleep(2)
    page.locator("#login-button").click(button="right")
    page.locator("#login-button").hover()
    page.locator("#login-button").click(force=True)
    page.locator("#login-button").press("Enter")
    page.locator("#login-button").click(position= {'x':0,'y':0})
    time.sleep(2)
    page.goto("https://www.emirates")