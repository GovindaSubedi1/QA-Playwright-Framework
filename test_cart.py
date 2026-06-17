from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.config import USERNAME, PASSWORD

def test_cart_validation(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)
    cart = CartPage(page)

    login.open()
    login.login(USERNAME, PASSWORD)

    inventory.add_product_to_cart()
    inventory.open_cart()

    item_name = cart.get_cart_item_name()

    assert item_name == "Sauce Labs Backpack"