from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pyautogui
import time 


driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://practice.expandtesting.com/download")

time.sleep(2)
file = driver.find_element(By.CSS_SELECTOR,"a[data-testid='1768249400207_A.xlsx']").click()
time.sleep(3)
pyautogui.press("Enter")
time.sleep(3)
driver.close()