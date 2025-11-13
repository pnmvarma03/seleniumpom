from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select

from selenium.webdriver.common.action_chains import ActionChains
import time
from webdriver_manager.chrome import ChromeDriverManager



service=Service(ChromeDriverManager().install())
driver=webdriver.Chrome(service=service)
driver.get("https://the-internet.herokuapp.com/javascript_alerts")
wait=WebDriverWait(driver,10)
t=wait.until(ec.element_to_be_clickable((By.XPATH,"//div/div/div/ul/li[1]/button[text()='Click for JS Alert']")))
action = ActionChains(driver)
action.move_to_element(t).double_click().perform()
time.sleep(5)
al=driver.switch_to.alert
time.sleep(3)
al.accept()
t3=wait.until(ec.element_to_be_clickable((By.XPATH,"//div/div/div/ul/li[3]/button[text()='Click for JS Prompt']")))
action.move_to_element(t3).click().perform()
a3=driver.switch_to.alert
a3.send_keys("manvi")
time.sleep(3)

a3.accept()
time.sleep(5)