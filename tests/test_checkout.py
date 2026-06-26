from time import sleep

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

from utilities.config_reader import (
    get_base_url,
    get_username,
    get_password
)


def test_checkout(driver):

    driver.get(get_base_url())

    login = LoginPage(driver)
    login.login(get_username(), get_password())

    inventory = InventoryPage(driver)
    inventory.add_backpack()
    inventory.open_cart()

    cart = CartPage(driver)
    assert cart.get_cart_item() == "Sauce Labs Backpack"

    checkout = CheckoutPage(driver)

    checkout.click_checkout()

    checkout.enter_first_name("John")
    checkout.enter_last_name("Doe")
    checkout.enter_postal_code("12345")

    sleep(10)   # <-- Don't touch anything. Just watch the browser.

    checkout.click_continue()

    sleep(10)   # <-- If it doesn't go to step 2, look at the page.

    assert "checkout-step-two" in driver.current_url