from selenium import webdriver
from selenium.webdriver.common.by import By
import time 


driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://practice.expandtesting.com/otp-login")

time.sleep(2)
email_input = driver.find_element(By.CSS_SELECTOR,"#email")
email_input.send_keys("practice@expandtesting.com")
time.sleep(2)
send_otp_btn = driver.find_element(By.CSS_SELECTOR,"#btn-send-otp")
send_otp_btn.click()
time.sleep(2)
otp_input = driver.find_element(By.CSS_SELECTOR,"#otp")
otp_input.send_keys("214365")
verify_otp = driver.find_element(By.CSS_SELECTOR,"#btn-send-verify")
verify_otp.click()
time.sleep(2)
welcome_text = driver.find_element(By.CSS_SELECTOR,"#username")
assert welcome_text.text == "Hi, Guest!", "OTP verfication failed!"
time.sleep(2)

driver.close()