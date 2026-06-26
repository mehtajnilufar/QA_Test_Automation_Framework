from pages.base_page import BasePage
from locators.logout_locators import LogoutLocators


class LogoutPage(BasePage):

    def open_menu(self):
        self.click(LogoutLocators.MENU)

    def logout(self):
        self.click(LogoutLocators.LOGOUT)

    def verify_logout(self):
        return self.driver.find_element(*LogoutLocators.LOGIN_BUTTON).is_displayed()