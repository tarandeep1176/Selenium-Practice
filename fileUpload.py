from selenium import webdriver
from selenium.webdriver.common.by import By
import time 


driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://practice.expandtesting.com/upload")

time.sleep(2)
file_input = driver.find_element(By.CSS_SELECTOR,"#fileInput")
file_input.send_keys("C:/Users/info/Downloads/dummy-pdf_2 (2).pdf")

time.sleep(2)
upload_btn = driver.find_element(By.CSS_SELECTOR,"#fileSubmit")
upload_btn.click()
time.sleep(2)
file_uploaded_text = driver.find_element(By.CSS_SELECTOR,"div[class='container'] h1")
assert file_uploaded_text.text == "File Uploaded!", "File not uploaded!"
time.sleep(2)

driver.close()