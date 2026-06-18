from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


class DriverFactory:

    @staticmethod
    def get_driver(driver_name):

        if driver_name.lower() == "chrome":
            driver = webdriver.Chrome(
                service=Service(
                    ChromeDriverManager().install()
                )
            )
        else:
            raise ValueError(f"Unsupported browser: {driver_name}")

        driver.maximize_window()
        driver.implicitly_wait(10)

        return driver