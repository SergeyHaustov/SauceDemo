from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from homework_2.pages.base_page import BasePage
from homework_2.pages.checkout_page import CheckoutPage


class CartPage(BasePage):


    CART_ITEMS = (By.CSS_SELECTOR, ".cart_item")
    ITEM = (By.CSS_SELECTOR, ".inventory-item")
    ITEM_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    ITEM_PRICE = (By.CSS_SELECTOR, ".inventory_item_price")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button[data-test^='remove-']")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CART_HEADER = (By.CSS_SELECTOR, "[data-test='title']")

    def wait_until_opened(self):
        self.wait.until(EC.url_contains("/cart.html"))
        return self

    def get_products(self):
        items = self.wait.until(EC.visibility_of_all_elements_located(self.CART_ITEMS))
        products = []
        for item in items:
            name = item.find_element(*self.ITEM_NAME).text
            products.append(name)
        return products

    def get_price(self, product_name):
        items = self.driver.find_elements(*self.CART_ITEMS)
        for item in items:
            name = item.find_element(*self.ITEM_NAME).text
            if name == product_name:
                return item.find_element(*self.ITEM_PRICE).text
        raise ValueError(f"{product_name} not found")

    def delete_from_cart(self, product_name):
        items = self.wait.until(EC.visibility_of_all_elements_located(self.CART_ITEMS))
        for item in items:
            name = item.find_element(*self.ITEM_NAME).text
            if name == product_name:
                item.find_element(*self.REMOVE_BUTTON).click()
                self.wait.until(EC.invisibility_of_element(item))
                return self
        raise ValueError(f"{product_name} not found")

    def go_to_checkout_page(self):
        self.click(self.CHECKOUT_BUTTON)
        return CheckoutPage(self.driver)
