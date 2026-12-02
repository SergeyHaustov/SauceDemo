import allure
import pytest

from homework_2.pages.login_page import LoginPage

@pytest.mark.negative
@pytest.mark.parametrize(
    "username,password",
    [
        ("standard_user", "secret_sauc"),
        ("admin", "admin"),
    ],
)
@allure.title("Неуспешная аутентификация")
@allure.description("Проверяем аутентификацию с некорректными кредами")
@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Аутентификация")
@allure.tag("UI")
def test_login_error(driver, username, password):
    with allure.step("Открываем страницу входа"):
        login_page = LoginPage(driver).open_login_page()
    with allure.step("Аутентификация"):
        login_page.login_error(username, password)
    allure.attach(
        driver.get_screenshot_as_png(),
        name="screenshot",
        attachment_type=allure.attachment_type.PNG
    )
    assert login_page.get_text(login_page.ERROR_MESSAGE) == (
        "Epic sadface: Username and password do not match any user in this service"
    )

@pytest.mark.negative
@allure.title("Аутентификация без пароля")
@allure.description("Проверяем вывод ошибки при аутентификации без пароля")
@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Аутентификация")
@allure.tag("UI")
def test_login_only_username(driver):
    with allure.step("Открываем страницу входа"):
        login_page = LoginPage(driver).open_login_page()
    with allure.step("Вводим только логин"):
        login_page.login_error("standard_user", "")
    allure.attach(
        driver.get_screenshot_as_png(),
        name="screenshot",
        attachment_type=allure.attachment_type.PNG
    )
    assert login_page.get_text(login_page.ERROR_MESSAGE) == (
        "Epic sadface: Password is required"
    )

@pytest.mark.negative
@allure.title("Аутентификация без логина")
@allure.description("Проверяем вывод ошибки при аутентификации без логина")
@allure.severity(allure.severity_level.NORMAL)
@allure.feature("Аутентификация")
@allure.tag("UI")
def test_login_only_password(driver):
    with allure.step("Открываем страницу входа"):
        login_page = LoginPage(driver).open_login_page()
    with allure.step("Вводим только пароль"):
        login_page.login_error("", "secret_sauce")
        allure.attach(
            driver.get_screenshot_as_png(),
            name="screenshot",
            attachment_type=allure.attachment_type.PNG
        )
    assert login_page.get_text(login_page.ERROR_MESSAGE) == (
        "Epic sadface: Username is required"
    )
