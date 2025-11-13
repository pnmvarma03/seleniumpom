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

driver.get("https://www.amazon.in/")
driver.maximize_window()
driver.save_screenshot("parent.png")
parent_window=driver.current_window_handle
ar=ActionChains(driver)
t=wait.until(ec.presence_of_element_located((By.XPATH,'//div/div[2]/div/form/div[2]/div/input[@id="twotabsearchtextbox"]')))
#ar.move_to_element(t).click().send_keys("iphone 16").send_keys(Keys.ENTER).perform()
t.send_keys("iphone 16")
t.send_keys(Keys.ENTER)
sub=wait.until(ec.presence_of_element_located((By.XPATH,'//div/img[@class="s-image"]')))
ar.move_to_element(sub).click().perform()
#t1=wait.until(ec.element_to_be_clickable((By.XPATH,"//div/div[2]/div/form/div/div/div[starts-with(@class,'nav-search-scope')]")))
#t1.click()
#time.sleep(7)
#c=wait.until(ec.presence_of_element_located((By.XPATH,'//select[@id="searchDropdownBox"]')))
#s=Select(c)
#s.select_by_visible_text("Baby")

#time.sleep(7)

#t2=wait.until(ec.element_to_be_clickable((By.XPATH,"//div/div/a[starts-with(@id,'nav-hambur')]")))
#t2.click()
#time.sleep(7)
#al=wait.until(ec.element_to_be_clickable((By.XPATH,'//div/div[2]/div/div/section[2]/ul/li/a/div[text()="Echo & Alexa"]')))
#al.click()
#time.sleep(4)
#arrow=wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR,'.hmenu-arrow-prev')))

#ar.move_to_element(arrow).click().perform()
#time.sleep(4)

#cross=wait.until(ec.element_to_be_clickable((By.XPATH,"//div[contains(@id,'hmenu-close')]")))
#cross.click()
#time.sleep(2)
#mx=wait.until(ec.element_to_be_clickable((By.XPATH,"//header/div/div[6]/div[2]/div/div/ul/li[2]/div/a[text()='MX Player']")))
#ar.move_to_element(mx).click().perform()

#pop=wait.until(ec.element_to_be_clickable((By.XPATH,"//h2[text()="Popular Web Series"]")
#ar.move_to_element(pop).click().perform()


#driver.maximize_window()

child_window=driver.window_handles

for i in child_window:
    
    if i!=parent_window:
        driver.switch_to.window(i)
        time.sleep(60)
        driver.save_screenshot("child_window1.png")
        print("get the name of child window",driver.title)
        time.sleep(30)
        print("get the name of child window",driver.title)
        driver.close()
driver.switch_to.window(parent_window)
time.sleep(2)
print("get the name of child window",driver.title)


#//div/div[2]/div/form/div/div/div[contains(@class,'nav-search-scope')]
#//div/div[2]/div/form/div/div/div/label[starts-with(@id,'sfor i in child_window:
    