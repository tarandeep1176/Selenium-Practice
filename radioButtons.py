from selenium import webdriver
from selenium.webdriver.common.by import By
import time 


driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://practice.expandtesting.com/radio-buttons")

time.sleep(2)
black = driver.find_element(By.CSS_SELECTOR,"#black")
black.click()
print(black.is_selected())
time.sleep(2)

football = driver.find_element(By.CSS_SELECTOR,"#football")
football.click()

print(football.is_selected())
time.sleep(2)
