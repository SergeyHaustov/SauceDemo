from selenium.webdriver.common.by import By

from homework_2.pages.base_page import BasePage
from homework_2.pages.cart_page import CartPage


class ProductsPage(BasePage):

    PRODUCTS = (By.CSS_SELECTOR, '.inventory_item')
    PRODUCT_NAME = (By.CSS_SELECTOR, '.inventory_item_name')
    ADD_TO_CART = (By.CSS_SELECTOR, "button[data-test^='add-to-cart-']")
    CART = (By.CSS_SELECTOR, '.shopping_cart_link')
    URL = "https://www.saucedemo.com/inventory.html"


    def add_to_cart(self, product_name):
        products = self.driver.find_elements(*self.PRODUCTS)
        for product in products:
            name = product.find_element(*self.PRODUCT_NAME).text
            if name == product_name:
                button = product.find_element(*self.ADD_TO_CART)
                button.click()
                return self
        raise ValueError("The product name is invalid")

    def go_to_cart(self):
        self.click(self.CART)
        return CartPage(self.driver)

