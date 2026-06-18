from selenium.webdriver.common.by import By
from pages.cart_page import BasePage

class CheckoutPage(BasePage):

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BTN = (By.ID, "continue")
    FINISH_BTN = (By.ID, "finish")

    def customer_information(self, first_name, last_name, postal_code):
        self.input_text(self.FIRST_NAME, first_name)
        self.input_text(self.LAST_NAME, last_name)
        self.input_text(self.POSTAL_CODE, postal_code)

    def click_continue(self):
        self.click_element(self.CONTINUE_BTN)

    def click_finish(self):
        self.click_element(self.FINISH_BTN)
