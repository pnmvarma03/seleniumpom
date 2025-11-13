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


@pytest.fixture(scope='class')
def init_setup(request):
    services=Service(ChromeDriverManager().install())
    w_driver=webdriver.Chrome(service=services)
    request.cls.driver=w_driver
    yield
    w_driver.quit()
@pytest.mark.usefixtures("init_setup")
class TestAmazon:
    
    def test_search(self):
        global parent_window
        global wait
        wait=WebDriverWait(self.driver,10)
        self.driver.get("https://www.amazon.in/")
        self.driver.maximize_window()
        parent_window=self.driver.current_window_handle
        ar=ActionChains(self.driver)
        t=wait.until(ec.presence_of_element_located((By.XPATH,'//div/div[2]/div/form/div[2]/div/input[@id="twotabsearchtextbox"]')))
        #ar.move_to_element(t).click().send_keys("iphone 16").send_keys(Keys.ENTER).perform()
        t.send_keys("iphone 16")
        t.send_keys(Keys.ENTER)
        sub=wait.until(ec.presence_of_element_located((By.XPATH,'//div/img[@class="s-image"]')))
        ar.move_to_element(sub).click().perform()
    def test_screen_shot(self):
        global parent_window
        child_window=self.driver.window_handles

        for i in child_window:
    
            if i!=parent_window:
                self.driver.switch_to.window(i)
                time.sleep(60)
                self.driver.save_screenshot("child_window1.png")
                print("get the name of child window",self.driver.title)
                time.sleep(30)
                print("get the name of child window",self.driver.title)
                self.driver.close()
        self.driver.switch_to.window(parent_window)
        time.sleep(2)
        print("get the name of child window",self.driver.title)