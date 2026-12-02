from selenium.webdriver.common.by import By

from homework_2.pages.base_page import BasePage
from homework_2.models.checkout_info import CheckoutInfo


class CheckoutPage(BasePage):

    FIRST_NAME_FIELD = (By.ID, "first-name")
    LAST_NAME_FIELD = (By.ID, "last-name")
    ZIP_CODE_FIELD = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    SUCCSES_MESSAGE = (By.CSS_SELECTOR, "[data-test='success']")
    URL = "https://www.saucedemo.com/checkout-step-one.html"

    def fill_form(self, info: CheckoutInfo):
        self.input(self.FIRST_NAME_FIELD, info.first_name)
        self.input(self.LAST_NAME_FIELD, info.last_name)
        self.input(self.ZIP_CODE_FIELD, info.zip_code)
        return self