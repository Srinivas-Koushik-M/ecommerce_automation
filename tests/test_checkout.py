# from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.checkout_complete_page import CheckoutCompletePage

from utils.logger import Logger
logger = Logger.get_logger()

from utils.json_reader import JsonReader

checkout_data = JsonReader.read_json("test_data/checkout_data.json")

customer = checkout_data["customer"]

import allure

@allure.feature("Checkout")
@allure.story("Complete Order")
@allure.severity(allure.severity_level.CRITICAL)

def test_complete_checkout(logged_in_user):

    logger.info("Checkout test started")

    driver = logged_in_user

    #login
    # login_page = LoginPage(driver)
    # login_page.login("standard_user","secret_sauce")

    #add product
    inventory_page = InventoryPage(driver)

    inventory_page.add_backpack_to_cart()
    logger.info("Backpack added to cart")

    inventory_page.open_cart()
    logger.info("Cart opened")


    #cart
    cart_page = CartPage(driver)

    cart_page.click_checkout()
    logger.info("Checkout initiated")

    #checkout
    checkout_page = CheckoutPage(driver)

    checkout_page.customer_information(customer["first_name"], customer["last_name"], customer["postal_code"])
    checkout_page.click_continue()
    checkout_page.click_finish()

    #verification
    complete_page = CheckoutCompletePage(driver)

    assert (complete_page.get_success_message() == "Thank you for your order!"), "order not place"
    logger.info("Checkout completed successfully")


