from selenium.webdriver.common.by import By

from homework_2.pages.base_page import BasePage


class OverviewPage(BasePage):

    FINISH_BUTTON = (By.ID, "finish")
    URL = "https://www.saucedemo.com/checkout-step-two.html"