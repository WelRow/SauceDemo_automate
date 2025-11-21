from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

class LoginAuto:
    def __init__(self, driver):
        self.driver = driver
        
    # Login with parameterized credentials
    def login_user(self, username, password):
        username_element = self.driver.find_element(By.ID, "user-name")
        username_element.send_keys(username)

        password_element = self.driver.find_element(By.ID, "password")
        password_element.send_keys(password)

        login_button = self.driver.find_element(By.ID, "login-button")
        login_button.click()
    


