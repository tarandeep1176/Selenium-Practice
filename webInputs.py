from selenium import webdriver
from selenium.webdriver.common.by import By
import time 


driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://practice.expandtesting.com/inputs")

time.sleep(2)
number_input = driver.find_element(By.CSS_SELECTOR,"#input-number")
number_input.send_keys("12345")
time.sleep(2)
text_input = driver.find_element(By.CSS_SELECTOR,"#input-text")
text_input.send_keys("Taran")
time.sleep(2)
password_input = driver.find_element(By.CSS_SELECTOR,"#input-password")
password_input.send_keys("admin123@")
time.sleep(2)
date_input = driver.find_element(By.CSS_SELECTOR,"#input-date")
date_input.send_keys("24-01-2025")
time.sleep(2)

display_input = driver.find_element(By.CSS_SELECTOR,"#btn-display-inputs")
display_input.click()
time.sleep(2)
number_output = driver.find_element(By.CSS_SELECTOR,"#output-number")
output1 = number_output.text
assert output1=="12345","Number Output is not correct"

time.sleep(2)
text_output = driver.find_element(By.CSS_SELECTOR,"#output-text")
output2 = text_output.text
time.sleep(2)
assert output2=="Taran","Text Output is not correct"

time.sleep(2)
password_output = driver.find_element(By.CSS_SELECTOR,"#output-password")
output3 = password_output.text
time.sleep(2)
assert output3=="admin123@","Password is not correct"

time.sleep(2)
date_output = driver.find_element(By.CSS_SELECTOR,"#output-date")
output4 = date_output.text
time.sleep(2)
assert output4=="24-01-2025","Date is not correct"

driver.close()