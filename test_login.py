from pages.login_page import LoginPage
from utils.config import USERNAME, PASSWORD

def test_valid_login(page):

    login = LoginPage(page)

    login.open()
    login.login(USERNAME, PASSWORD)

    assert "inventory" in page.url


def test_invalid_login(page):

    login = LoginPage(page)

    login.open()
    login.login("wrong_user", "wrong_pass")

    error = login.get_error_message()

    assert "Username and password do not match" in error