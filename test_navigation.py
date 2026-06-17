from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import USERNAME, PASSWORD

def test_navigation_flow(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.open()
    login.login(USERNAME, PASSWORD)

    inventory.open_cart()

    assert "cart" in page.url

    page.go_back()

    assert "inventory" in page.url