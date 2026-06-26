from pages.base_page import BasePage
from selenium.webdriver.common.by import By


class InventoryPage(BasePage):

    TITLE = (By.CLASS_NAME, "title")
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART = (By.CLASS_NAME, "shopping_cart_link")

    def verify_inventory_page(self):
        return self.get_text(self.TITLE)

    def add_backpack(self):
        self.click(self.ADD_BACKPACK)

    def open_cart(self):
        self.click(self.CART)