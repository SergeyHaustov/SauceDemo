from selenium.webdriver.common.by import By

from homework_2.pages.base_page import BasePage
from homework_2.pages.products_page import ProductsPage


class LoginPage(BasePage):

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.CLASS_NAME, "submit-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def open_login_page(self):
        self.driver.get("https://www.saucedemo.com/")
        return self

    def login(self, username, password):
        self.input(self.USERNAME, username)
        self.input(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
        return ProductsPage(self.driver)

