# Test script to make sure selenium is working correctly

from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

# In Ubuntu, firefox and geckodriver are installed by snap by default. It needs to be
# specified directly.
options = Options()
service = Service()
service.executable_path = '/snap/bin/geckodriver'
options.binary_location = '/snap/firefox/current/usr/lib/firefox/firefox'

driver = webdriver.Firefox(options=options, service=service)
driver.get('http://www.google.com')

elem = driver.find_element(By.NAME, 'q')
elem.clear()
elem.send_keys('hello world')
elem.send_keys(Keys.RETURN)
time.sleep(10)
# [TODO] Getting Permission errors when closing the driver. Need to fix this
driver.close()