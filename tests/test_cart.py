from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

from utilities.config_reader import (
    get_base_url,
    get_username,
    get_password
)


def test_add_product_to_cart(driver):

    driver.get(get_base_url())

    login = LoginPage(driver)

    login.login(
        get_username(),
        get_password()
    )

    inventory = InventoryPage(driver)

    assert inventory.verify_inventory_page() == "Products"

    inventory.add_backpack()

    inventory.open_cart()

    cart = CartPage(driver)

    assert cart.get_cart_item() == "Sauce Labs Backpack"