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
def init_driver(request):
    service=Service(ChromeDriverManager().install())
    web_driver=webdriver.Chrome(service=service)
    request.cls.driver=web_driver
    yield
    web_driver.quit()