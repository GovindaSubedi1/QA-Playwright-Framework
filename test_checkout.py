from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.config import USERNAME, PASSWORD

def test_checkout_process(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)

    login.open()
    login.login(USERNAME, PASSWORD)

    inventory.add_product_to_cart()
    inventory.open_cart()

    cart.checkout()

    checkout.fill_information(
        "Govinda",
        "Subedi",
        "44600"
    )

    checkout.continue_checkout()
    checkout.finish_checkout()

    success = checkout.success_message()

    assert "Thank you for your order!" in success