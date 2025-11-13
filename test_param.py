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
def init__setup(request):
    service=Service(ChromeDriverManager().install())
    web_driver=webdriver.Chrome(service=service)
    request.cls.driver=web_driver
    yield
    web_driver.quit()

@pytest.mark.usefixtures("init__setup")
class Testlogin:
    @pytest.mark.parametrize("username,password",[("student","Password123"),("student1","Password1234"),("student12","Password1234")])
    def test_login_page(self,username,password):
        global wait
        wait=WebDriverWait(self.driver,10)
        ar=ActionChains(self.driver)
        self.driver.get("https://practicetestautomation.com/practice-test-login/")
        name=wait.until(ec.presence_of_element_located((By.XPATH,'//input[@name="username"]')))
        name.send_keys(username)
        password_f=wait.until(ec.presence_of_element_located((By.XPATH,'//input[@name="password"]')))
        password_f.send_keys(password)
        su=wait.until(ec.element_to_be_clickable((By.XPATH,'//button[@id="submit"]')))
        su.click()
        
        
        
    