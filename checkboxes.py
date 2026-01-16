from selenium import webdriver
from selenium.webdriver.common.by import By

import time 


driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://practice.expandtesting.com/checkboxes")

time.sleep(2)
checkboxes = driver.find_elements(By.CLASS_NAME,"form-check-input")

for box in checkboxes:
    if not box.is_selected():
        box.click()
        print("Box is selected",box.text)
    else:
        print("Box is not selected.",box.text)
time.sleep(2)