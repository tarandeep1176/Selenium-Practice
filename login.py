from selenium import webdriver
from selenium.webdriver.common.by import By
import time 


driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://practice.expandtesting.com/login")

time.sleep(2)
username = driver.find_element(By.CSS_SELECTOR,"#username")
username.send_keys("practice")
time.sleep(2)
password = driver.find_element(By.CSS_SELECTOR,"#password")
password.send_keys("SuperSecretPassword!")
time.sleep(2)

login_btn = driver.find_element(By.CSS_SELECTOR,"#submit-login")
login_btn.click()
time.sleep(2)
welcome_text = driver.find_element(By.CSS_SELECTOR,"#username")
assert welcome_text.text == "Hi, practice!", "Login failed!"
time.sleep(2)
logout_btn = driver.find_element(By.CLASS_NAME,"button.secondary.radius.btn.btn-danger")
logout_btn.click()
