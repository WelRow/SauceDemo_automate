import pytest
from selenium.webdriver.common.by import By
from login import LoginAuto

def test_success_login(driver):
    login_auto = LoginAuto(driver)
    login_auto.login_user("standard_user", "secret_sauce")
    assert login_auto.driver.current_url == "https://www.saucedemo.com/inventory.html"

def test_failed_login(driver):
    login_auto = LoginAuto(driver)
    login_auto.login_user("standard", "wrongpassword")
    assert login_auto.driver.current_url != "https://www.saucedemo.com/inventory.html"

