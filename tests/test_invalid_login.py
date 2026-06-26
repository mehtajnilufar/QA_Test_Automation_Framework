from pages.login_page import LoginPage
from utilities.config_reader import get_base_url


def test_invalid_login(driver):

    driver.get(get_base_url())

    login = LoginPage(driver)

    login.login(
        "wrong_user",
        "wrong_password"
    )

    assert "Epic sadface" in login.get_error()