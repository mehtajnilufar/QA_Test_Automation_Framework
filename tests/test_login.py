from pages.login_page import LoginPage
from utilities.config_reader import (
    get_base_url,
    get_username,
    get_password
)


def test_valid_login(driver):
    driver.get(get_base_url())

    login = LoginPage(driver)

    login.login(
        get_username(),
        get_password()
    )

    assert "inventory" in driver.current_url