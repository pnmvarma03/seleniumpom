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

class Login_page:
    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(self.driver,10)
        self.user_xpath='//input[@name="username"]'
        self.password_xpath='//input[@name="password"]'
        self.submit_xpath='//button[@type="submit"]'
    def get_user(self,username_loc):
        t=self.wait.until(ec.presence_of_element_located((By.XPATH,self.user_xpath)))
        t.send_keys(username_loc)
    def get_password(self,password_loc):
        
        t1=self.wait.until(ec.presence_of_element_located((By.XPATH,self.password_xpath)))
        
        t1.send_keys(password_loc)
    def submi(self):
        t2=self.wait.until(ec.element_to_be_clickable((By.XPATH,self.submit_xpath)))
        t2.click()