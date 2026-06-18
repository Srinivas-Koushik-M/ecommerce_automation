import time

from utils.driver_factory import DriverFactory

def test_launch_browser():

    driver = DriverFactory.get_driver("chrome")

    driver.get("https://www.saucedemo.com")
    time.sleep(5)
    print(driver.title)

    assert "Swag Labs" in driver.title

    driver.quit()













