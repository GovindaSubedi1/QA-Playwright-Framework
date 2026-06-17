class InventoryPage:

    def __init__(self, page):
        self.page = page

        self.add_to_cart_btn = "#add-to-cart-sauce-labs-backpack"
        self.remove_btn = "#remove-sauce-labs-backpack"
        self.cart_icon = ".shopping_cart_link"
        self.menu_btn = "#react-burger-menu-btn"
        self.logout_btn = "#logout_sidebar_link"

    def add_product_to_cart(self):
        self.page.click(self.add_to_cart_btn)

    def remove_product(self):
        self.page.click(self.remove_btn)

    def open_cart(self):
        self.page.click(self.cart_icon)

    def logout(self):
        self.page.click(self.menu_btn)
        self.page.click(self.logout_btn)