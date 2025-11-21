from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class InventoryAuto:
    def __init__(self, driver):
        self.driver = driver
    
    # adds backpack to cart
    def add_item_in_cart(self):
        add_to_cart_button = self.driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
        add_to_cart_button.click()
    
    # navigates to cart
    def go_to_cart(self):
        shopping_cart = self.driver.find_element(By.CLASS_NAME, "shopping_cart_link")
        shopping_cart.click()

    def item_price_sort_low_to_high(self):
        menu = self.driver.find_element(By.CLASS_NAME, "product_sort_container")
        menu.click()

        menu.send_keys(Keys.DOWN + Keys.DOWN + Keys.ENTER)