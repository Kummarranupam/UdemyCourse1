import time

from playwright.sync_api import Page

def test_selectdropdownx(page: Page):
    page.goto("https://www.salesforce.com/products/free-trial/developer/")
    # page.get_by_label("Country/region").select_option("United States")
    # time.sleep(2)
    # page.get_by_role("combobox", name="Country/Region").select_option("India")
    # time.sleep(2)
    # page.get_by_role("combobox", name="Country/Region").select_option(value ="Anguilla")
    # time.sleep(2)
    # page.get_by_role("combobox", name="Country/Region").select_option(index=4)
    # time.sleep(2)


    dropdownOptions = page.get_by_role("combobox", name="Country/Region").get_by_role("option").all_text_contents()
    print("Total number of options in dropdown: ", len(dropdownOptions))
    for option in dropdownOptions:
        print(option)



























