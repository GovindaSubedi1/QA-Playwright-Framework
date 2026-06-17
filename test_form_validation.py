from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.config import USERNAME, PASSWORD

def test_checkout_form_validation(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)

    login.open()
    login.login(USERNAME, PASSWORD)

    inventory.add_product_to_cart()
    inventory.open_cart()

    cart.checkout()

    checkout.fill_information("", "", "")
    checkout.continue_checkout()

    error = checkout.validation_message()

    assert "First Name is required" in error