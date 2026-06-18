from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutCompletePage(BasePage):

    SUCCESS_MESSAGE = (By.CLASS_NAME, 'complete-header')

    def get_success_message(self):
        return self.get_element_text(self.SUCCESS_MESSAGE)