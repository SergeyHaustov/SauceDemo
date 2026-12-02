from selenium.webdriver.common.by import By

from homework_2.pages.base_page import BasePage


class CompletePage(BasePage):

    COMPLETE_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")
    URL = "https://www.saucedemo.com/checkout-complete.html"