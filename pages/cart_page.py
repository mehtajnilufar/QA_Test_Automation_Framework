from pages.base_page import BasePage
from selenium.webdriver.common.by import By


class CartPage(BasePage):

    CART_ITEM = (By.CLASS_NAME, "inventory_item_name")

    def get_cart_item(self):
        return self.get_text(self.CART_ITEM)