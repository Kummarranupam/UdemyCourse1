import time
from playwright.sync_api import Page
def test_multiselectdropdown(page: Page):
    page.goto("https://testpages.eviltester.com/pages/forms/html-form/")
    time.sleep(2)
    page.get_by_role("listbox").select_option(["Selection Item 1","Selection Item 3"])
    time.sleep(5)
    # multioption = page.get_by_role("listbox").get_by_role("option").all_text_contents()
    # #multioption = page.get_by_role("listbox").get_by_role("option").all_inner_texts()
    # print("Total number of options in dropdown: ", len(multioption))
    # for option in multioption:
    #     print(option)
    multiSelectOptions = page.get_by_role("listbox").get_by_role("option")
    for i in range(multiSelectOptions.count()):
        #print(multiSelectOptions.nth(i).text_content())
        print(multiSelectOptions.nth(i).inner_text())