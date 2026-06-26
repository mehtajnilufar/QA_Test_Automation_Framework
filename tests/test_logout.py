from pages.login_page import LoginPage
from pages.logout_page import LogoutPage

from utilities.config_reader import (
    get_base_url,
    get_username,
    get_password
)


def test_logout(driver):

    driver.get(get_base_url())

    login = LoginPage(driver)

    login.login(
        get_username(),
        get_password()
    )

    logout = LogoutPage(driver)

    logout.open_menu()

    logout.logout()

    assert logout.verify_logout()