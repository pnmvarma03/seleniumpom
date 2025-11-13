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
driver.get("https://www.practice-ucodeacademy.com/frames?utm_source=chatgpt.com")
driver.maximize_window()
time.sleep(5)
t=wait.until(ec.element_to_be_clickable((By.XPATH,'//div/div/ul/li[1]/a[text()="Nested Frames"]')))
ar.move_to_element(t).click().perform()
driver.implicitly_wait(4)
fr1=driver.switch_to.frame("frame-top")
driver.implicitly_wait(2)

driver.switch_to.frame("frame-right")

driver.implicitly_wait(2)
driver.switch_to.default_content()
driver.back()
ifr=wait.until(ec.element_to_be_clickable((By.XPATH,'//div/div/ul/li[2]/a[text()="iFrame"]')))

ar.move_to_element(ifr).click().perform()
fr1=driver.switch_to.frame("mce_0_ifr")
t1=driver.find_element(By.ID,'tinymce')
t1.send_keys("manmvith")

timeee.sleep(5)

#frame=driver.switch_to.frame("iframeResult")
#f=wait.until(ec.element_to_be_clickable((By.XPATH,'//select[@id="cars"]')))
#s=Select(f)
#s.select_by_visible_text("Volvo")
#time.sleep(5)
#su=wait.until(ec.element_to_be_clickable((By.XPATH,'//input[@type="submit"]')))
#ar.move_to_element(su).click().perform()

#time.sleep(4)
#driver.switch_to.default_content()
