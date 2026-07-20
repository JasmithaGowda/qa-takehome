from playwright.sync_api import sync_playwright

BASE_URL = "http://localhost:8000"


def launch_application(page):
    page.goto(BASE_URL)
    page.wait_for_load_state("networkidle")


def test_application_launch(page):
    print("\nTest Case 1 : Launch Application")
    launch_application(page)
    assert page.title() != "", "Application failed to launch"
    print("PASS")


def test_verify_products(page):
    print("\nTest Case 2 : Verify Products")
    launch_application(page)
    products = page.locator("//h3[text()='Laptop Stand']/following-sibling::div")
    assert products.count() > 0, "Products not displayed"
    print("PASS")


def test_add_to_cart(page):
    print("\nTest Case 3 : Add To Cart")
    launch_application(page)
    page.locator("//h3[text()='Wireless Headphones']/following-sibling::div").first.click()
    page.locator("//span[@id='nav-cart']").click()
    cart = page.locator("//span[text()='1']")
    assert cart.count() == 1, "Product not added"
    print("PASS")

def test_out_of_stock(page):
    print("\nTest Case 4 : Out Of Stock")
    launch_application(page)
    cart_before = page.locator("//span[@id='nav-cart']").text_content()
    page.locator("//h3[text()='USB-C Cable']/following-sibling::div").click()
    page.wait_for_timeout(1000)
    cart_after = page.locator("//span[@id='nav-cart']").text_content()

    assert cart_before == cart_after, \
        "BUG: Out-of-stock product was added to the cart."

    print("out of stock product is added to cart-PASS")

def test_cart_count(page):
    print("\nTest Case 5 : Verify Cart Count")
    launch_application(page)
    # Initial cart count should be 0
    cart = page.locator("//span[@id='nav-cart']")
    assert "(1)" in cart.text_content()
    # Add first product
    page.locator("//h3[text()='Wireless Headphones']/following-sibling::div").click()
    page.wait_for_timeout(1000)
    assert "(1)" in cart.text_content(), "Cart count not updated to 1"
    # Add second product
    page.locator("//h3[text()='Laptop Stand']/following-sibling::div").click()
    page.wait_for_timeout(1000)
    assert "(2)" in cart.text_content(), "Cart count not updated to 2"
    print("PASS")


def test_remove_from_cart(page):
    print("\nTest Case 6 : Remove Item From Cart")
    launch_application(page)
    page.locator("//h3[text()='Wireless Headphones']/following-sibling::div").click()
    page.locator("//span[@id='nav-cart']").click()
    page.locator("//div[@class='cart-row']//following-sibling::div[text()='Remove']").first.click()
    page.locator("//div[@class='cart-row']//following-sibling::div[text()='Remove']").first.click()
    page.wait_for_timeout(1000)
    cart = page.locator("//span[@id='nav-cart']")
    assert "(0)" in cart.text_content(), "Item was not removed from cart"

    print("PASS")

def test_quantity_limit(page):
    print("\nTest Case 7 : Verify Quantity Cannot Exceed Stock")
    launch_application(page)
    page.locator("//h3[text()='Laptop Stand']/following-sibling::div").click()
    page.locator("//span[@id='nav-cart']").click()
    plus_btn = page.locator("//div[@class='qty-btn' and @data-delta='1']")
    plus_btn.click()
    plus_btn.click()
    plus_btn.click()

    page.wait_for_timeout(1000)

    qty = page.locator("//span[@class='qty']").text_content()
    print("Quantity:", qty)

    assert qty == "3", "BUG: Quantity exceeded available stock."

    print("PASS")

def test_money_format(page):
    print("\nTest Case : Verify Monetary Values Have Two Decimal Places")
    launch_application(page)
    page.locator("//span[@id='nav-cart']").click()
    tax = page.locator("//div[contains(text(),'Tax')]").text_content()
    total = page.locator("//div[@class='grand']").text_content()
    import re
    assert re.search(r"\$\d+\.\d{2}$", tax), \
        "Tax is not displayed with exactly two decimal places."
    assert re.search(r"\$\d+\.\d{2}$", total), \
        "Total is not displayed with exactly two decimal places."
    print("PASS")

def test_discount_code(page):
    print("\nTest Case 9 : Verify Discount Code")
    launch_application(page)
    page.locator("//h3[text()='Wireless Headphones']/following-sibling::div").click()
    page.locator("//span[@id='nav-cart']").click()
    subtotal = page.locator("//div[contains(text(),'Subtotal')]").text_content()
    page.locator("//input[@placeholder='Discount code']").fill("SAVE10")

    page.locator("//div[@id='apply-discount']").click()

    page.wait_for_timeout(1000)

    discount = page.locator("//div[contains(text(),'Discount')]").text_content()

    assert "-$0.00" not in discount, "Discount was not applied"

    print("PASS")

def test_tax_calculation(page):
    print("\nTest Case 10 : Verify Tax Calculation")
    launch_application(page)
    page.locator("//h3[text()='Wireless Headphones']/following-sibling::div").click()

    page.locator("//span[@id='nav-cart']").click()
    subtotal_text = page.locator("//div[contains(text(),'Subtotal')]").text_content()
    subtotal = float(subtotal_text.split("$")[1])
    tax_text = page.locator("//div[contains(text(),'Tax')]").text_content()
    tax = float(tax_text.split("$")[1])
    expected_tax = round(subtotal * 0.08, 2)
    assert round(tax, 2) == expected_tax, \
        "Tax calculation is incorrect."

    print("PASS")

def test_shipping_charge(page):
    print("\nTest Case 11 : Verify Shipping Charge")
    launch_application(page)
    page.locator("//h3[text()='Wireless Headphones']/following-sibling::div").click()
    page.locator("//span[@id='nav-cart']").click()
    shipping = page.locator("//div[contains(text(),'Shipping')]").text_content()
    assert "$5.00" in shipping, \
        "Shipping charge is incorrect."

    print("PASS")

def test_total_calculation(page):
    print("\nTest Case 12 : Verify Total Calculation")
    launch_application(page)
    page.locator("//h3[text()='Wireless Headphones']/following-sibling::div").click()
    page.locator("//span[@id='nav-cart']").click()
    subtotal = float(
        page.locator("//div[contains(text(),'Subtotal')]")
        .text_content()
        .split("$")[1]
    )
    discount = float(
        page.locator("//div[contains(text(),'Discount')]")
        .text_content()
        .split("$")[-1]
    )
    tax = float(
        page.locator("//div[contains(text(),'Tax')]")
        .text_content()
        .split("$")[1]
    )

    shipping = float(
        page.locator("//div[contains(text(),'Shipping')]")
        .text_content()
        .split("$")[1]
    )

    total = float(
        page.locator("//div[@class='grand']")
        .text_content()
        .split("$")[1]
    )

    expected_total = round(subtotal - discount + tax + shipping, 2)

    assert round(total, 2) == expected_total, \
        "Total calculation is incorrect."

    print("PASS")


def test_checkout_and_order_confirmation(page):
    print("\nTest Case 13 : Verify Checkout and Order Confirmation")

    launch_application(page)
    page.locator("//h3[text()='Wireless Headphones']/following-sibling::div").click()
    page.locator("//span[@id='nav-cart']").click()
    total_before = page.locator("//div[@class='grand']").text_content()
    page.locator("//div[@id='go-checkout']").click()
    page.locator("//input[@id='name']").fill("John")
    page.locator("//input[@id='email']").fill("john123@gmail.com")
    page.locator("//div[@id='place-order']").click()

    page.wait_for_load_state("networkidle")
    assert page.locator("text='Your order has been placed'").is_visible(), \
        "Order confirmation message not displayed"
    total_after = page.locator("//div[@class='grand']").text_content()

    assert total_before == total_after, \
        "Incorrect total shown on confirmation page"

    print("PASS")

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=2000)
        page = browser.new_page()
        tests = [
            test_application_launch,
            test_verify_products,
            test_add_to_cart,
            test_out_of_stock,
            test_cart_count,
            test_remove_from_cart,
            test_quantity_limit,
            test_money_format,
            test_discount_code,
            test_tax_calculation,
            test_shipping_charge,
            test_total_calculation,
            test_checkout_and_order_confirmation

        ]

        for test in tests:
            try:
                test(page)
            except AssertionError as e:
                print(f"FAIL : {e}")
            except Exception as e:
                print(f"ERROR : {e}")
        browser.close()


if __name__ == "__main__":
    main()