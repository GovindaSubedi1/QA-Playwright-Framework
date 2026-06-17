from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import USERNAME, PASSWORD

def test_add_remove_cart(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.open()
    login.login(USERNAME, PASSWORD)

    inventory.add_product_to_cart()

    assert page.locator(".shopping_cart_badge").text_content() == "1"

    inventory.remove_product()

    assert page.locator(".shopping_cart_badge").count() == 0