from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import USERNAME, PASSWORD

def test_logout(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.open()
    login.login(USERNAME, PASSWORD)

    inventory.logout()

    assert "saucedemo" in page.url