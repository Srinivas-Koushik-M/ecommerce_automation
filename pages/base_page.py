from selenium.common import NoSuchElementException, TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:

    def __init__(self, driver: WebDriver):
        """Initialises the base page with the WebDriver and an explicit wait helper."""
        self.driver = driver
        # Standard 10-second wait for all elements
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator: tuple[str, str]) -> WebElement:
        """Waits for an element to be present in the DOM and returns it."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click_element(self, locator: tuple[str, str]) -> None:
        """Waits for an element to be clickable and then performs a click action."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def input_text(self, locator: tuple[str, str], text: str) -> None:
        """Finds an element, clears any existing text, and inputs new text."""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_element_text(self, locator: tuple[str, str]) -> str:
        """Waits for an element to be visible and returns its text content."""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def is_visible(self, locator):
        """Checks if an element is visible."""
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            return element.is_displayed()
        except NoSuchElementException, TimeoutException:
            return False

    def wait_for_visibility( self, locator, timeout=10):

        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))