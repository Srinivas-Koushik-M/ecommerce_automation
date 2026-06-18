import pytest
from pages.login_page import LoginPage # Your type-safe page object file
from utils.json_reader import JsonReader # Your JSON reader util file



# 1. Read and strongly-type the data from your JSON file
data = JsonReader.read_json("test_data/login_data.json")
test_cases: list[tuple[str, str, str]] = [
    (tc["username"], tc["password"], tc["expected"])
    for tc in data["test_cases"]
]


@pytest.mark.parametrize("username, password, expected_status", test_cases)
def test_user_login(driver, username, password, expected_status):
    driver.get("https://www.saucedemo.com")

    # Initialize the login Page Object
    login_page = LoginPage(driver)

    # Execute the action method
    login_page.login(username, password)



    # Assert the final outcome
    if expected_status == "success":
        assert "inventory" in driver.current_url
    else:
        assert "Epic sadface" in login_page.get_error_message()


 # def test_login(driver, username, password, expected):
#
#     driver.get("https://www.saucedemo.com")
#
#     login_page = LoginPage(driver)
#
#     login_page.login(username, password)
#
#     if expected == "success":
#
#         assert "inventory" in driver.current_url
#
#     else:
#
#         assert "Epic sadface" in login_page.get_error_message()

# import time
# import pytest
from utils import json_reader
from utils.json_reader import JsonReader
# from pages.login_page import LoginPage

# @pytest.mark.parametrize(
#     "username,password,expected",
#     [
#         ("standard_user", "secret_sauce", "success"),
#         ("standard_user", "wrong123", "failure"),
#         ("wronguser", "secret_sauce", "failure"),
#         ("", "secret_sauce", "failure"),
#         ("standard_user", "", "failure")
#     ]
# )

# from utils.json_reader import JsonReader

# data = JsonReader.read_json(
#     "test_data/login_data.json"
# )

# test_cases = [
#     (
#         tc["username"],
#         tc["password"],
#         tc["expected"]
#     )
#     for tc in data["test_cases"]
# ]
#
# @pytest.mark.parametrize("username,password,expected", test_cases)
#
# def test_login(driver, username, password, expected):
#
#     driver.get("https://www.saucedemo.com")
#
#     login_page = LoginPage(driver)
#
#     login_page.login(username, password)
#
#     if expected == "success":
#
#         assert "inventory" in driver.current_url
#
#     else:
#
#         assert "Epic sadface" in login_page.get_error_message()

# def test_login(driver):
#
#     data = JsonReader.read_json(
#         "test_data/login_data.json"
#     )
#     username = data["valid_user"]["username"]
#     password = data["valid_user"]["password"]
#
#     driver.get("https://www.saucedemo.com")
#
#     login_page = LoginPage(driver)
#
#     login_page.login(
#         username,
#         password
#     )
#     time.sleep(3)
#
#     assert "inventory" in driver.current_url