from selenium.webdriver.common.by import By


class CheckoutLocators:

    CHECKOUT = (By.ID, "checkout")

    FIRST_NAME = (By.ID, "first-name")

    LAST_NAME = (By.ID, "last-name")

    POSTAL_CODE = (By.ID, "postal-code")

    CONTINUE = (By.ID, "continue")

    FINISH = (By.ID, "finish")

    SUCCESS = (By.CLASS_NAME, "complete-header")