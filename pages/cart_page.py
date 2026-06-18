from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):

    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_product_name(self):
        return self.get_element_text(self.PRODUCT_NAME)

    def click_checkout_button(self):
        self.get_element_text(self.CHECKOUT_BUTTON)

    def click_checkout(self):
        self.click_element(self.CHECKOUT_BUTTON)

    def click_checkout(self):
        self.click_element(
            self.CHECKOUT_BUTTON
        )