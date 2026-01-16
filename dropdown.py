from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time 


driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://practice.expandtesting.com/dropdown")

time.sleep(2)
option_dropdown = driver.find_element(By.CSS_SELECTOR,"#dropdown")
time.sleep(2)
option_dropdown.click()
select_option = Select(option_dropdown)
time.sleep(2)
select_option.select_by_visible_text("Option 2")

time.sleep(2)
page_dropdown = driver.find_element(By.CSS_SELECTOR,"#elementsPerPageSelect")
select_page = Select(page_dropdown)

select_page.select_by_value("50")
time.sleep(2)

country_dropdown = driver.find_element(By.CSS_SELECTOR,"#country")
select_country = Select(country_dropdown)

select_country.select_by_visible_text("India")
time.sleep(2)