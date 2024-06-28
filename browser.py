import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import yaml

conf = yaml.safe_load(open("config/conf.yaml", "r"))
login = yaml.safe_load(open("information.yaml", "r"))
chrome_options = webdriver.ChromeOptions()
# chrome_options.add_argument('--headless')  # Run in headless mode
selenium_service = Service(ChromeDriverManager().install())

leadfeed_url = lambda index: conf["url"]["leadfeed"] + f"&page={str(index)}"

wait = lambda: time.sleep(2)

def get_location_index(location , buttons : list):
    location = [ b.text for b in buttons]

def get_loged_driver():
    dr = webdriver.Chrome(service=selenium_service, options=chrome_options)
    dr.get(conf["url"]["login"])

    while True:
        try:
            dr.find_element(By.XPATH, conf["xpath"]["mail"]).send_keys(login["mail"])
            dr.find_element(By.XPATH, conf["xpath"]["password"]).send_keys(login["password"])
            dr.find_element(By.XPATH, conf["xpath"]["sign-in"]).click()
            while True:
                try:
                    dr.find_element(By.XPATH, conf["xpath"]["hello"])
                    break

                except:
                    pass

            break
        except:
            pass
    return dr


def send_anyway(dr):
    try:
        dr.find_element(By.XPATH, conf["xpath"]["send-anyway"]).click()

    except:
        pass
    return dr


def write_info(driver):
    # , dont forget to insert XPATH of the option in a yaml file
    # click on  the box of options
    while True:
        try:
            driver.find_element(By.XPATH, conf["xpath"]["location-box"]).click()
            wait()
            # select the prefered option and click on it
            driver.find_element(By.XPATH, conf["xpath"]["location-options"]).click()
            wait()
            # select the sub option that you want and click on it  do not forget to save the xpath
            driver.find_element(By.XPATH, conf["xpath"]["location-place"]).click()

            # select_template
            driver.find_element(By.XPATH, conf["xpath"]["template-box"]).click()
            wait()
            driver.find_element(By.XPATH, conf["xpath"]["select-template"]).click()
            # message

            textarea = driver.find_element(By.XPATH, conf["xpath"]["message-box"])
            text = textarea.text

            name = driver.find_element(By.XPATH, conf["xpath"]["name"]).text.split(" ")[-1]

            textarea.clear()

            textarea.send_keys(text.replace("XYZ", name))

            # select_availability
            driver.find_element(By.XPATH, conf["xpath"]["availability-box"]).click()

            # driver.find_element(By.XPATH , '//*[@id="sendMessage_availabilityDetails"]').send_keys("Provide appropriate alternatives")
            # price

            driver.find_element(By.XPATH, conf["xpath"]["price-box"]).send_keys("Contact us for best price.")

            driver.find_element(By.XPATH, conf["xpath"]["submit"]).click()
            break
        except:
            wait()
    wait()
    return driver


driver = get_loged_driver()
driver.get(leadfeed_url("2"))
last_index = ""
while True:
    try:
        last_index = driver.find_element(By.XPATH, conf["xpath"]["last-index"]).text
        break
    except:
        pass

last_index = int(last_index)
for page in range(last_index - 1):
    keep_page = True
    while keep_page:
        cards = driver.find_elements(By.CSS_SELECTOR, ".ant-table-row.ant-table-row-level-0")
        buttons = []

        for btn in cards:
            try:
                check_btn = btn.find_element(By.CLASS_NAME, "ant-btn-group")
                print(check_btn.text)
                if check_btn.text == "I'm available":
                    buttons.append(check_btn)
            except:
                pass
        if len(buttons) == 0:
            keep_page = False
        else:
            buttons[0].click()
            time.sleep(2)
            driver = send_anyway(driver)
            wait()
            driver = write_info(driver)
            time.sleep(5)
            driver.back()
    time.sleep(3)
    driver.get(leadfeed_url(page + 2))  # use plus 2 because we want to skip the first page that we already use it

input()
