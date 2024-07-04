from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

from locations import *

chrome_options = webdriver.ChromeOptions()
headless = login["headless"] == True
if headless :
    chrome_options.add_argument('--headless')
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    # Run in headless mode
selenium_service = Service(ChromeDriverManager().install())
start_time = 0
count = 1


def get_location_index(location , buttons: list) :
    locations = [b.text for b in buttons]
    # print(locations)
    index = closest_location(location=location , locations=locations)
    if index :
        return index
    else :
        return closest_location(location=location , locations=locations)


def get_loged_driver() :
    if headless :
        dr = webdriver.Chrome(options=chrome_options)
    else :
        dr = webdriver.Chrome(service=selenium_service , options=chrome_options)
    dr.get(conf["url"]["login"])

    while True :
        try :
            dr.find_element(By.XPATH , conf["xpath"]["mail"]).send_keys(login["mail"])
            dr.find_element(By.XPATH , conf["xpath"]["password"]).send_keys(login["password"])
            dr.find_element(By.XPATH , conf["xpath"]["sign-in"]).click()
            while True :
                try :
                    dr.find_element(By.XPATH , conf["xpath"]["hello"])
                    break

                except :
                    pass

            break
        except :
            pass
    return dr


def send_anyway(dr) :
    try :
        dr.find_element(By.XPATH , conf["xpath"]["send-anyway"]).click()

    except :
        pass
    return dr


def write_info(driver) :
    # , dont forget to insert XPATH of the option in a yaml file
    # click on  the box of options
    while True :
        try :
            global start_time , count
            if start_time == 0 :
                start_time = time.time()
            driver.find_element(By.XPATH , conf["xpath"]["location-box"]).click()
            wait()
            # select the prefered option and click on it
            location_options = driver.find_element(By.XPATH , "/html/body/div[9]/div/div/div/ul").find_elements(
                By.CSS_SELECTOR , "li")
            prefered_location = driver.find_element(By.XPATH ,
                                                    '//*[@id="root"]/section/section/main/div/div[3]/div[1]/div[2]/div[3]/div/p').text
            index = get_location_index(location=prefered_location , buttons=location_options)
            if index is None :
                index = 0
            location_options[index].click()
            wait(1)

            # select the sub option that you want and click on it  do not forget to save the xpath
            driver.find_element(By.XPATH , conf["xpath"]["location-place"]).click()

            # select_template
            driver.find_element(By.XPATH , conf["xpath"]["template-box"]).click()
            # wait()
            driver.find_element(By.XPATH , conf["xpath"]["select-template"]).click()
            # message

            # textarea = driver.find_element(By.XPATH, conf["xpath"]["message-box"])
            # text = textarea.text
            #
            name = driver.find_element(By.XPATH , conf["xpath"]["name"]).text.split(" ")[-1]

            #
            # textarea.clear()
            #
            # textarea.send_keys(text.replace("XYZ", name))

            # select_availability
            driver.find_element(By.XPATH , conf["xpath"]["availability-box"]).click()

            # price

            driver.find_element(By.XPATH , conf["xpath"]["price-box"]).send_keys("Contact us for best price.")

            print(f"sending to {name} N:{count} , time : {time.time() - start_time} ")
            count = count + 1
            driver.find_element(By.XPATH , conf["xpath"]["submit"]).click()
            wait()
            break
        except :
            wait()
    # wait()
    return driver


if __name__ == "__main__" :
    print("login . . .")
    while True :
        try :
            driver = get_loged_driver()

            driver.set_window_size(1900 , 1200)  # width, height

            zoom_level = 1  # 150%
            driver.get(leadfeed_url("1"))

            driver.execute_script(f"document.body.style.zoom='{zoom_level * 100}%'")

            # last_index = ""
            # while True:
            #     try:
            #         last_index = driver.find_element(By.XPATH, conf["xpath"]["last-index"]).text
            #         break
            #     except:
            #         pass

            # last_index = int(last_index)
            for page in range(10) :
                keep_page = True
                while keep_page :
                    wait()
                    try :
                        cards = driver.find_elements(By.CSS_SELECTOR , ".ant-table-row.ant-table-row-level-0")
                        buttons = []

                        for btn in cards :
                            try :
                                # driver.execute_script(f"document.body.style.zoom='{zoom_level * 100}%'")
                                check_btn = btn.find_element(By.CLASS_NAME , "ant-btn-group")

                                if check_btn.text == "I'm available" :
                                    buttons.append(check_btn)
                                    break
                                    # print(check_btn.text)
                            except :
                                pass
                        if len(buttons) == 0 :
                            keep_page = False
                        else :
                            # input()
                            # if len(buttons)<3:
                            #     driver.execute_script("window.scrollBy(0, 9000);")
                            # wait()
                            # start = time.time()
                            while True :
                                try :
                                    driver.execute_script("arguments[0].focus();" , buttons[0])
                                    buttons[0].click()
                                    break

                                except :
                                    print("button not clickable")
                                    pass
                            # print(driver.title)
                            # driver.get("https://host.headbox.com/messaging/ddbb9da8-d988-4a47-97d3-6e9ace5e468e?&from=leadfeed")
                            wait(1)

                            driver = send_anyway(driver)
                            wait(1)
                            driver = write_info(driver)
                            # wait()
                            driver.back()

                    except :
                        pass
                driver.get(leadfeed_url(page + 2))
                print(f"go to page number {page + 2}")
                wait(1)  # use plus 2 because we want to skip the first page that we already use it
        except :
            driver.close()
    print("end of service")
