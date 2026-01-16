from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time 


driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://practice.expandtesting.com/form-validation")

time.sleep(2)
contact_name = driver.find_element(By.CSS_SELECTOR,"#validationCustom01")
contact_name.clear()
contact_name.send_keys("hjkshkfd")

number = driver.find_element(By.CSS_SELECTOR,"#validationCustom05")
number.send_keys("012-345678")
number_error = driver.find_element(By.CSS_SELECTOR, ".invalid-feedback").text
assert number_error == "Please provide your Contact number." , "Validation failed"
date = driver.find_element(By.CSS_SELECTOR,"input[name='pickupdate']")
date.send_keys("13-02-2027")

dropdown = driver.find_element(By.CSS_SELECTOR,"#validationCustom04")
select = Select(dropdown)
select.select_by_visible_text("cash on delivery")

register_btn = driver.find_element(By.CSS_SELECTOR,"button[type='submit']").click()
time.sleep(2)
