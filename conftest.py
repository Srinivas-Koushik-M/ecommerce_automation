import pytest
from selenium import webdriver
import os

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()

    options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False
    })

    driver = webdriver.Chrome(options=options)

    yield driver

    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield

    report = outcome.get_result()

    if report.when == "call" and report.failed:

      driver = item.funcargs.get("driver")

      if driver:
          os.makedirs("screenshots",exist_ok=True)
          screenshot_path = f"screenshots/{item.name}.png"
          driver.save_screenshot(screenshot_path)



from utils.config_reader import ConfigReader
config = ConfigReader.read_config()

@pytest.fixture
def logged_in_user(driver):
    driver.get(config["base_url"])

    login_page = LoginPage(driver)
    login_page.login(config["username"],config["password"])

    return driver

from pages.login_page import LoginPage



from utils.api_headers import APIHeaders
@pytest.fixture
def api_headers():
    api_headers = APIHeaders.default_headers()
    return api_headers


print("CONFTEXT LOADED")
# from utils.api_headers import APIHeaders


# @pytest.fixture
# def api_headers():
#     return APIHeaders.default_headers()


from api.auth_api import AuthAPI
from utils.token_manager import TokenManager

@pytest.fixture
def auth_token(scope="session"):

    response = AuthAPI.login("emilys","emilyspass")

    token = response.json()["accessToken"]

    TokenManager.set_token(token)

    return token