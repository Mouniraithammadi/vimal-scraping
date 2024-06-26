from playwright.sync_api import Playwright, sync_playwright, expect
import time

# Start Playwright
playwright = sync_playwright().start()
context = playwright.firefox.launch_persistent_context("profile", headless=False)

# Open the first page in the context
page = context.pages[0]
page.goto("https://clutch.co/developers/dot-net")

# Focus on the input field and type 'united'
input_xpath = '//*[@id="location_input"]'
page.focus(input_xpath)
page.fill(input_xpath, 'united')

# Wait for options to load and click on the first option
first_option_xpath = '//*[@id="location_list"]/a[1]'
page.wait_for_selector(first_option_xpath)
page.click(first_option_xpath)

# Wait to observe the action
time.sleep(5)

# Close the browser context
context.close()
playwright.stop()
