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
import pytest



@pytest.fixture(scope='module')
def setup():
    global driver
    
    
    service=Service(ChromeDriverManager().install())
    driver=webdriver.Chrome(service=service)
    driver.get("https://www.amazon.in/")
    driver.implicitly_wait(10)
    
    yield 
    driver.quit()
@pytest.mark.usefixtures("setup")
def test_amazon():
    global wait
    global parent_window
    wait=WebDriverWait(driver,10)
    ar=ActionChains(driver)
    parent_window=driver.current_window_handle
    t=wait.until(ec.presence_of_element_located((By.XPATH,'//div/div[2]/div/form/div[2]/div/input[@id="twotabsearchtextbox"]')))
    #ar.move_to_element(t).click().send_keys("iphone 16").send_keys(Keys.ENTER).perform()
    t.send_keys("iphone 16")
    t.send_keys(Keys.ENTER)
    sub=wait.until(ec.presence_of_element_located((By.XPATH,'//div/img[@class="s-image"]')))
    ar.move_to_element(sub).click().perform()
def test_ss():
    global parent_window
    child_window=driver.window_handles

    for i in child_window:
    
        if i!=parent_window:
            driver.switch_to.window(i)
            time.sleep(10)
            driver.save_screenshot("child_window1.png")
            print("get the name of child window",driver.title)
            driver.close()
    driver.switch_to.window(parent_window)
    time.sleep(2)
    print("get the name of child window",driver.title)
    
    