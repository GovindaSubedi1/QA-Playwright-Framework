class CheckoutPage:

    def __init__(self, page):
        self.page = page

        self.first_name = "#first-name"
        self.last_name = "#last-name"
        self.postal_code = "#postal-code"

        self.continue_btn = "#continue"
        self.finish_btn = "#finish"

        self.complete_msg = ".complete-header"
        self.error_msg = "h3"

    def fill_information(self, fname, lname, postal):
        self.page.fill(self.first_name, fname)
        self.page.fill(self.last_name, lname)
        self.page.fill(self.postal_code, postal)

    def continue_checkout(self):
        self.page.click(self.continue_btn)

    def finish_checkout(self):
        self.page.click(self.finish_btn)

    def success_message(self):
        return self.page.locator(self.complete_msg).text_content()

    def validation_message(self):
        return self.page.locator(self.error_msg).text_content()