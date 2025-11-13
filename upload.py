from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
import time

service=Service(ChromeDriverManager().install())

driver=webdriver.Chrome(service=service)

wait=WebDriverWait(driver,20)
ar=ActionChains(driver)

driver.get("https://www.w3schools.com/howto/howto_html_file_upload_button.asp")
t=driver.find_element(By.XPATH,'//input[@id="myFile"]')
f_p=r"C:\selinium\manvith\script.py"
t.send_keys(f_p)
driver.implicitly_wait(5)