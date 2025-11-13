from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.action_chains import ActionChains
import time
from webdriver_manager.chrome import ChromeDriverManager



service=Service(ChromeDriverManager().install())
driver=webdriver.Chrome(service=service)
wait=WebDriverWait(driver,10)
driver.get("https://www.amazon.com/")
time.sleep(4)
driver.maximize_window()

time.sleep(4)

driver.save_screenshot("man.png")

time.sleep(4)

try:
    d=wait.until(EC.element_to_be_clickable((By.XPATH,'//input[@data-action-type="DISMISS"]')))
    d.click()
    time.sleep(3)
    print("yes")
except:
    print("dismiss is not working")
dot=wait.until(EC.element_to_be_clickable((By.XPATH,'//div[@id="nav-main"]/div/a/i')))
dot.click()
time.sleep(5)

prime=wait.until(EC.element_to_be_clickable((By.XPATH,'//div[@id="hmenu-content"]/div/section/ul/li/a')))
prime.click()

d=wait.until(EC.element_to_be_clickable((By.XPATH,'//div[@data-parent-menu-id="1"]/section/ul/li[1]/a')))
time.sleep(2)
a=ActionChains(driver)
a.move_to_element(d).click().perform()

time.sleep(3)
r=wait.until(EC.element_to_be_clickable((By.XPATH,'//div[@id="nav-belt"]/div[3]/div/div/a')))
r.click()   
#r1=wait.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="icp-language-settings"]/div[2]/div/div/label')))
#print("element found")
#r1.click()

ho=wait.until(EC.element_to_be_clickable((By.XPATH,'//div[@class="nav-right"]/div/div[2]/a')))
a.move_to_element(ho).perform()
c=wait.until(EC.presence_of_element_located((By.XPATH,'//select[@id="searchDropdownBox"]')))
time.sleep(3)
c1=Select(c)
c1.select_by_visible_text("Baby")
driver.switch_to.new_window('tab')

time.sleep(2)
tabs = driver.window_handles
time.sleep(2)
driver.switch_to.window(tabs[0])
time.sleep(2)
driver.switch_to.window(tabs[-1])
time.sleep(5)
#driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
#time.sleep(10)
#t=wait.until(EC.presence_of_element_located((By.XPATH,'//input[@name="username"]')))
#t.send_keys("Admin")
#time.sleep(5)
#p=wait.until(EC.presence_of_element_located((By.XPATH,'//input[@name="password"]')))
#p.send_keys("admin123")
#time.sleep(5)
#c=wait.until(EC.element_to_be_clickable((By.XPATH,'//button[@type="submit"]')))
#c.click()
#time.sleep(8)
#ad=wait.until(EC.element_to_be_clickable((By.XPATH,'//div[@id="app"]/div[1]/div[1]/aside/nav/div[2]/ul/li/a')))
#ad.click()
#time.sleep(3)
#u=wait.until(EC.element_to_be_clickable((By.XPATH,'//i[@class="oxd-icon bi-chevron-down"]')))
#u.click()
#time.sleep(2)
#u1=Select(u)
#u1.select_by_visible_text("Users")

#drp=wait.until(EC.element_to_be_clickable((By.XPATH,'//div[@class="oxd-layout-container"]/div[2]/div[1]/div[1]/div[1]/div[2]/div[3]/button')))
#drp.click()
#time.sleep(3)
#d=Select(drp)
#d.select_by_visible_text("Admin")
#time.sleep(8)








