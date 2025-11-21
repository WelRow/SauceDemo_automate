import pytest
from selenium.webdriver.common.by import By
from login import LoginAuto
from inventory import InventoryAuto

# tests to see if backpack is in cart after adding it
def test_add_item_to_cart(driver):
    login_auto = LoginAuto(driver)
    inventory_auto = InventoryAuto(driver)

    login_auto.login_user("standard_user", "secret_sauce")
    inventory_auto.add_item_in_cart()
    inventory_auto.go_to_cart()

    assert inventory_auto.driver.find_element(By.CLASS_NAME, "inventory_item_name").text == "Sauce Labs Backpack"

def test_item_price_sort_low_to_high(driver):
    login_auto = LoginAuto(driver)
    inventory_auto = InventoryAuto(driver)

    login_auto.login_user("standard_user", "secret_sauce")
    inventory_auto.item_price_sort_low_to_high()

    # add assert to here
    # and make a linkedin post about this
