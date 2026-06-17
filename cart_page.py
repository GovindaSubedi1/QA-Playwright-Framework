class CartPage:

    def __init__(self, page):
        self.page = page

        self.cart_item = ".inventory_item_name"
        self.checkout_btn = "#checkout"

    def get_cart_item_name(self):
        return self.page.locator(self.cart_item).text_content()

    def checkout(self):
        self.page.click(self.checkout_btn)