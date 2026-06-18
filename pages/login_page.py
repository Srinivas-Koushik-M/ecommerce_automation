# pages/login_page.py
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.remote.webelement import WebElement


class LoginPage(BasePage):
    # 1. Keep locators strictly inside the Page Object
    USERNAME_INPUT: tuple[str, str] = (By.ID, "user-name")
    PASSWORD_INPUT: tuple[str, str] = (By.ID, "password")
    LOGIN_BUTTON: tuple[str, str] = (By.ID, "login-button")
    ERROR_MESSAGE: tuple[str, str] = (By.CSS_SELECTOR, "[data-test='error']")

    # 2. Wrap actions into clean, readable methods
    def login(self, username: str, password: str) -> None:
        self.input_text(self.USERNAME_INPUT, username)
        self.input_text(self.PASSWORD_INPUT, password)
        self.click_element(self.LOGIN_BUTTON)

    def get_error_message(self):
        return self.get_element_text(self.ERROR_MESSAGE)

# from pages.base_page import BasePage
# from selenium.webdriver.common.by import By

# class LoginPage(BasePage):

    # USERNAME = (By.ID, "user-name")
    # PASSWORD = (By.ID, "password")
    # LOGIN_BUTTON = (By.ID, "login-button")
    # ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    # def login(self, username, password):
    #     self.type(self.USERNAME, username)
    #     self.type(self.PASSWORD, password)
    #     self.click(self.LOGIN_BUTTON)

    # def get_error_message(self):
    #     return self.get_text(self.ERROR_MESSAGE)