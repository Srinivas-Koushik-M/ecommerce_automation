from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):

    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    BACKPACK_ADD_CART = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def add_backpack_to_cart(self):
        self.click_element(self.BACKPACK_ADD_CART)

    def open_cart(self):
        self.click_element(self.CART_BADGE)

    def get_cart_count(self):
        return self.get_element_text(self.CART_ICON)