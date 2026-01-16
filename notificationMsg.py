from selenium import webdriver
from selenium.webdriver.common.by import By
import time 


driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://practice.expandtesting.com/notification-message-rendered")

time.sleep(2)
file_input = driver.find_element(By.CSS_SELECTOR,"a[href='/notification-message']")
file_input.click()
time.sleep(2)
notification_msg = driver.find_element(By.CSS_SELECTOR,"div[id='flash'] b")
if(notification_msg.text == "Action successful"):
    print("Action successful") 
elif(notification_msg.text == "Action unsuccessful, please try again"):
    print("Action unsuccessful, please try again")

time.sleep(2)

driver.close()