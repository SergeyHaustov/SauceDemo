from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_cart(driver):
    driver.get("https://www.saucedemo.com/")
    username = driver.find_element(By.ID, "user-name")
    password = driver.find_element(By.NAME, "password")
    login_btn = driver.find_element(By.CLASS_NAME, "submit-button")
    username.send_keys("standard_user")
    password.send_keys("secret_sauce")
    login_btn.click()

    bike_light_btn = driver.find_element(By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-bike-light']")
    bike_light_btn.click()
    shopping_cart = driver.find_element(By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    shopping_cart.click()
    cart_item = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".cart_item"))
    )
    item_name = cart_item.find_element(By.CSS_SELECTOR, ".inventory_item_name")
    item_price = cart_item.find_element(By.CSS_SELECTOR, ".inventory_item_price")
    assert item_name.text == "Sauce Labs Bike Light" and item_price.text == "$9.99"

