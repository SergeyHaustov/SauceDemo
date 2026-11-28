import allure
import pytest

from homework_2.pages.login_page import LoginPage


@pytest.mark.positive
@allure.title("Добавление товара в корзину")
@allure.description("Добавляем товар в корзину и проверяем, что товар есть в корзине")
@allure.severity(allure.severity_level.BLOCKER)
@allure.feature("Корзина")
@allure.tag("UI")
def test_order(driver):
    product_name = "Sauce Labs Bike Light"
    login_page = LoginPage(driver)

    with allure.step("Логин, кладем товар в корзину, заходим в корзину"):
        cart_page = (
            login_page
            .open_login_page()
            .login("standard_user", "secret_sauce")
            .add_to_cart(product_name)
            .go_to_cart()
            .wait_until_opened()
        )

    allure.attach(
        driver.get_screenshot_as_png(),
        name="Корзина после добавления товара",
        attachment_type=allure.attachment_type.PNG
    )

    products = cart_page.get_products()

    assert product_name in products

    assert cart_page.get_price(product_name) == "$9.99"


@pytest.mark.positive
@allure.title("Удаление товара из корзины")
@allure.description("Удаляем товар из корзины и проверяем, что товара нет в корзине")
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Корзина")
@allure.tag("UI")
def test_remove_from_cart(driver):
    product_name = "Sauce Labs Bike Light"
    login_page = LoginPage(driver)

    with allure.step("Логин, кладем товар в корзину, заходим в корзину, удаляем товар"):
        cart_page = (
            login_page
            .open_login_page()
            .login("standard_user", "secret_sauce")
            .add_to_cart(product_name)
            .go_to_cart()
            .wait_until_opened()
            .delete_from_cart(product_name)
        )

        allure.attach(
            driver.get_screenshot_as_png(),
            name="Корзина после удаления товара",
            attachment_type=allure.attachment_type.PNG
        )

    assert not any(item.is_displayed() for item in driver.find_elements(*cart_page.CART_ITEMS))
