from playwright.sync_api import Page
import time
from random_data import RandomData
def test_runner(page: Page):
    page.goto("https://www.saucedemo.com/")
    random = RandomData()
    fname=random.get_first_name()
    page.get_by_placeholder("Username").fill(fname)
    page.wait_for_timeout(3000)


