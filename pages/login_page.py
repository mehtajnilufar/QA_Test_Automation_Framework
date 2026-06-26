from pages.base_page import BasePage
from locators.login_locators import LoginLocators


class LoginPage(BasePage):

    def login(self, username, password):
        self.enter_text(LoginLocators.USERNAME, username)
        self.enter_text(LoginLocators.PASSWORD, password)
        self.click(LoginLocators.LOGIN_BUTTON)

    def get_error(self):
        return self.get_text(LoginLocators.ERROR_MESSAGE)