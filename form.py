from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
import os

options = Options()
service = Service()
service.executable_path = '/snap/bin/geckodriver'
options.binary_location = '/snap/firefox/current/usr/lib/firefox/firefox'

driver = webdriver.Firefox(options=options, service=service)
driver.get('file://' + (os.path.join(os.getcwd(), 'form_example.html')))

# Locating elements in an html file
login_form = driver.find_element(By.ID, 'loginForm')
username = driver.find_element(By.NAME, 'username')
login_form_absolute = driver.find_element(By.XPATH, '/html/body/form[1]')
login_form_relative = driver.find_element(By.XPATH, '//form[1]')
login_form_id = driver.find_element(By.XPATH, '//form[@id="loginForm"]')
content = driver.find_element(By.CLASS_NAME, 'content')
print(f'The login element is: {login_form}')
print(f'The username element is: {username}')
print(f'The login by Xpath (absolute) element is: {login_form}')
print(f'The login by Xpath (relative) element is: {login_form}')
print(f'The login by Xpath (id) element is: {login_form}')
print(f'The content class element is: {content}')
driver.close()