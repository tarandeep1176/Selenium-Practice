from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time 


driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://practice.expandtesting.com/dynamic-pagination-table")

time.sleep(2)
dropdown = driver.find_element(By.CSS_SELECTOR,"select[name='example_length']")
time.sleep(2)
dropdown.click()
select_option = Select(dropdown)
time.sleep(2)
select_option.select_by_visible_text("5")

nextBtn = driver.find_element(By.CSS_SELECTOR,"a[data-dt-idx='next']")
nextBtn.click()
time.sleep(2)
info = driver.find_element(By.CSS_SELECTOR,"#example_info")
assert info.text == "Showing 6 to 10 of 10 entries", "Pagination not working"
time.sleep(2)