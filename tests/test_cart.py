from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def test_add_product_and_verify_cart(driver):
    driver.get("https://www.saucedemo.com")

    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()

    assert (inventory_page.get_cart_count() == "1"), f"{inventory_page.get_cart_count()}"

    cart_page = CartPage(driver)

    assert (cart_page.get_product_name() == "Sauce Labs Backpack")


