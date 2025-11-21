import pytest
from selenium.webdriver.common.by import By
from inventory import InventoryAuto
from login import LoginAuto
from checkout import CheckoutAuto


def test_success_checkout(driver):
    checkout_auto = CheckoutAuto(driver)
    login_auto = LoginAuto(driver)
    inventory_auto = InventoryAuto(driver)

    login_auto.login_user("standard_user", "secret_sauce")
    inventory_auto.add_item_in_cart()
    inventory_auto.go_to_cart()
    checkout_auto.go_to_checkout_info()
    checkout_auto.checkout_with_info("Josias", "Kanyinda", "28262")
    checkout_auto.finish_checkout()

    assert checkout_auto.driver.find_element(By.CLASS_NAME, "complete-header").text == "Thank you for your order!"