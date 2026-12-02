import allure
import pytest

from homework_2.models.checkout_info import CheckoutInfo
from homework_2.pages.cart_page import CartPage
from homework_2.pages.complete_page import CompletePage
from homework_2.pages.login_page import LoginPage
from homework_2.pages.overview_page import OverviewPage


@pytest.mark.negative
@pytest.mark.parametrize(
"info, expected_error",
    [
        (
            CheckoutInfo(first_name="Ivan", last_name="Sauce", zip_code=""),
            "Error: Postal Code is required",
        ),
        (
            CheckoutInfo(first_name="", last_name="Sauce", zip_code="123"),
            "Error: First Name is required",
        ),
        (
            CheckoutInfo(first_name="Ivan", last_name="", zip_code="123"),
            "Error: Last Name is required",
        ),
    ],
    ids=["without-postal-code", "without-first-name", "without-last-name"],
)
@allure.title("Ввод данных покупателя")
@allure.description("Проверяем форму ввода без Postal Code")
@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Ввод данных покупателя")
@allure.tag("UI")
def test_checkout_page_error(driver, info, expected_error):
    login_page = LoginPage(driver)

    with allure.step("Логин, переходим в корзину, переходим к подтверждению"):
        checkout_page = (
            login_page
            .open_login_page()
            .login("standard_user", "secret_sauce")
            .go_to_cart()
            .wait_until_opened()
            .go_to_checkout_page()
            .fill_form(info)
        )
    with allure.step("Подтверждаем форму"):
        checkout_page.click(checkout_page.CONTINUE_BUTTON)

    allure.attach(
        driver.get_screenshot_as_png(),
        name="screenshot",
        attachment_type=allure.attachment_type.PNG
    )

    assert checkout_page.get_text(checkout_page.ERROR_MESSAGE) == expected_error



@pytest.mark.positive
@allure.title("Ввод данных покупателя")
@allure.description("Проверяем форму ввода с валидными данными")
@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Ввод данных покупателя")
@allure.tag("UI")
def test_checkout_page_success(driver):
    login_page = LoginPage(driver)
    overview_page = OverviewPage(driver)
    complete_page = CompletePage(driver)

    info = CheckoutInfo(
        first_name="Ivan",
        last_name="Sauce",
        zip_code="123"
    )
    with allure.step("Логин, переходим в корзину, переходим к подтверждению"):
        checkout_page = (
            login_page
            .open_login_page()
            .login("standard_user", "secret_sauce")
            .go_to_cart()
            .wait_until_opened()
            .go_to_checkout_page()
            .fill_form(info)
        )
    with allure.step("Переходим к проверке введенных данных"):
        checkout_page.click(checkout_page.CONTINUE_BUTTON)
    with allure.step("Подтверждаем данные"):
        overview_page.click(overview_page.FINISH_BUTTON)

    allure.attach(
        driver.get_screenshot_as_png(),
        name="screenshot",
        attachment_type=allure.attachment_type.PNG
    )

    assert complete_page.get_text(complete_page.COMPLETE_HEADER) == (
        "Thank you for your order!"
    )


@pytest.mark.positive
@allure.title("Ввод данных покупателя")
@allure.description("Проверяем отмену на форме ввода данных покупателя")
@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Ввод данных покупателя")
@allure.tag("UI")
def test_checkout_cancel(driver):
    login_page = LoginPage(driver)
    cart_page = CartPage(driver)
    with allure.step("Логин, переходим в корзину, переходим к подтверждению"):
        checkout_page = (
            login_page
            .open_login_page()
            .login("standard_user", "secret_sauce")
            .go_to_cart()
            .wait_until_opened()
            .go_to_checkout_page()
        )
    with allure.step("Отменяем ввод данных"):
        checkout_page.click(checkout_page.CANCEL_BUTTON)

    allure.attach(
        driver.get_screenshot_as_png(),
        name="screenshot",
        attachment_type=allure.attachment_type.PNG
    )
    assert cart_page.get_text(cart_page.CART_HEADER) == "Your Cart"
