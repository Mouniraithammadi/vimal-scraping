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

info = yaml.safe_load(open("information.yaml", "r"))
chrome_options = webdriver.ChromeOptions()
# chrome_options.add_argument('--headless')  # Run in headless mode
selenium_service = Service(ChromeDriverManager().install())

leadfeed_url = lambda index: info["url"]["leadfeed"] + f"&page={str(index)}"




def get_loged_driver():
    dr = webdriver.Chrome(service=selenium_service, options=chrome_options)
    dr.get(info["url"]["login"])

    while True:
        try:
            dr.find_element(By.XPATH, info["xpath"]["mail"]).send_keys(info["login"]["mail"])
            dr.find_element(By.XPATH, info["xpath"]["password"]).send_keys(info["login"]["password"])
            dr.find_element(By.XPATH, info["xpath"]["sign-in"]).click()
            while True:
                try:
                    dr.find_element(By.XPATH, info["xpath"]["hello"])
                    break

                except:
                    pass

            break
        except:
            pass
    return dr


def send_anyway(dr):

    while True:
        panel = dr.find_element(By.CLASS_NAME , "banner-container")
        try:
            if "Relevance AI thinks you have an average chance of matching with this enquiry".lower() not in  panel.find_element(By.CSS_SELECTOR , "h3").text.lower():
                panel.find_elements(By.CSS_SELECTOR , "a")[-1].click()
            break
        except:
            pass
    return dr

def write_info(driver):

    # , dont forget to insert XPATH of the option in a yaml file
    # click on  the box of options
    driver.find_element(By.XPATH , '//*[@id="root"]/section/section/main/div/div[3]/div[2]/div/div/form/div[1]/div/div/span/span/span' ).click()

    # select the prefered option and click on it
    driver.find_element(By.XPATH , "/html/body/div[9]/div/div/div/ul/li[3]").click()
    # select the sub option that you want and click on it  do not forget to save the xpath
    driver.find_element(By.XPATH, "/html/body/div[9]/div/div/div/ul[2]/li[1]").click()
    #select_template
    driver.find_element(By.XPATH, '//*[@id="root"]/section/section/main/div/div[3]/div[2]/div/div/form/div[2]/div[2]/div/span/span/span').click()
    driver.find_element(By.XPATH , '/html/body/div[10]/div/div/div/ul/li[1]').click()
    #message
    textarea = driver.find_element(By.XPATH, '//*[@id="sendMessage_text"]')
    text = textarea.text
    name = driver.find_element(By.XPATH,'//*[@id="root"]/section/section/main/div/div[3]/div[2]/div/div/form/span[2]/text()[2]').text
    textarea.clear()
    textarea.send_keys(text.replace("XYZ", name))
    #select_availability
    driver.find_element(By.XPATH, '//*[@id="sendMessage_isAvailable"]/label[1]/span[1]/input').click()

    driver.find_element(By.XPATH , '//*[@id="sendMessage_availabilityDetails"]').send_keys("Provide appropriate alternatives")
    #price
    driver.find_element(By.XPATH , '//*[@id="sendMessage_pricingDetails"]').send_keys("Contact us for best price.")


    return driver






driver = get_loged_driver()
driver.get(leadfeed_url("1"))
last_index = ""
while True:
    try:
        last_index = driver.find_element(By.XPATH, info["xpath"]["last-index"]).text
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
        if len(buttons) == 0 :
            keep_page = False
        else:
            buttons[0].click()
            driver = send_anyway(driver)



















    driver.get(leadfeed_url(page+2)) # use plus 2 because we want to skip the first page that we already use it

input()
