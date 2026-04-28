import time

from playwright.sync_api import Playwright

def test_recordvideo(playwright:Playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context(record_video_dir="videos/")
    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    time.sleep(5)
    context.close()
    browser.close()

