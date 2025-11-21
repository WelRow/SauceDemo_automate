from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By


class CheckoutAuto:
    def __init__(self, driver):
        self.driver = driver

    def go_to_checkout_info(self):
        checkout_button = self.driver.find_element(By.ID, "checkout")
        checkout_button.click()

    def checkout_with_info(self, fname, lname, postalcode):
        first_name = self.driver.find_element(By.ID, "first-name")
        first_name.send_keys(fname)
        last_name = self.driver.find_element(By.ID, "last-name")
        last_name.send_keys(lname)
        postal_code = self.driver.find_element(By.ID, "postal-code")
        postal_code.send_keys(postalcode)
    
    def finish_checkout(self):
        continue_button = self.driver.find_element(By.ID, "continue")
        continue_button.click()

        finish_button = self.driver.find_element(By.ID, "finish")
        finish_button.click()

    
        