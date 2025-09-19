import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

@pytest.fixture
def driver():
    # webdriver-manager will download a matching driver when you run the tests
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()

def take_screenshot(driver, name):
    out = os.path.join(os.getcwd(), "screenshots")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, f"{name}.png")
    driver.save_screenshot(path)
    return path

def test_login_valid(driver):
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)
    assert "inventory" in driver.current_url.lower()
    take_screenshot(driver, "login_valid")

def test_login_invalid(driver):
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("wrong_password")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)
    # error banner appears with data-test attribute
    error_message = driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text
    take_screenshot(driver, "login_invalid")
    assert "username and password do not match" in error_message.lower()
