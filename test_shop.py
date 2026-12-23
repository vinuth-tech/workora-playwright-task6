"""Browser tests for the demo shop, written with Playwright for Python.

Workora Software Testing, Task 6. Serve the shop first (see the guide), then
run every test from this folder with:

    python -m pytest -v

pytest.ini makes every run open the shop at http://127.0.0.1:8000, run the
browser without a window (headless), and keep a screenshot of every failed
test in the test-results folder.

One test is finished as a model. Write at least four more from your Task 1
test cases. Each test checks one rule in testing-pack/requirements.md.
"""
from playwright.sync_api import Page, expect


def add_to_cart(page: Page, product: str) -> None:
    """Click Add to cart on one product's card, for example "Pen set"."""
    card = page.get_by_role("article").filter(has_text=product)
    card.get_by_role("button", name="Add to cart").click()


# CA-1  Adding the same product again adds one more to the same line.
# CA-4  The cart count and every total update as soon as the cart changes.

def test_adding_a_product_twice_makes_one_line_of_two(page: Page):
    page.goto("/")
    add_to_cart(page, "Notebook pack")
    add_to_cart(page, "Notebook pack")
    expect(page.get_by_role("link", name="Cart (2)")).to_be_visible()
    expect(page.get_by_label("Quantity")).to_have_value("2")
    expect(page.locator("#t-subtotal")).to_have_text("250.00")


def fill_signup(page: Page, password: str) -> None:
    """Fill the sign-up form with dummy data and select Create account."""
    page.get_by_label("Full name").fill("Asha Rao")
    page.get_by_label("Email").fill("asha@example.com")
    page.get_by_label("Mobile number").fill("9876543210")
    page.get_by_label("Password", exact=True).fill(password)
    page.get_by_label("Confirm password").fill(password)
    page.get_by_label("I agree to the terms").check()
    page.get_by_role("button", name="Create account").click()


# TC-11, SU-8
def test_valid_signup_welcomes_and_clears_passwords(page: Page):
    page.goto("/")
    fill_signup(page, "abc12345")
    expect(page.get_by_text("Account created. Welcome, Asha!")).to_be_visible()
    expect(page.get_by_label("Password", exact=True)).to_have_value("")
    expect(page.get_by_label("Confirm password")).to_have_value("")


# TC-06, SU-4
def test_password_of_7_characters_is_refused(page: Page):
    page.goto("/")
    fill_signup(page, "abc1234")
    expect(page.locator("#password-error")).not_to_be_empty()
    expect(page.get_by_text("created. Welcome")).to_have_count(0)


# TC-13, CA-2
def test_quantity_of_11_is_refused(page: Page):
    page.goto("/")
    add_to_cart(page, "Notebook pack")
    quantity = page.get_by_label("Quantity")
    quantity.fill("11")
    quantity.press("Tab")
    expect(page.locator("#cart-error")).not_to_be_empty()
    expect(page.get_by_label("Quantity")).to_have_value("1")


# TC-43, PR-6
def test_delivery_is_free_at_exactly_999(page: Page):
    page.goto("/")
    add_to_cart(page, "Pen set")
    quantity = page.get_by_label("Quantity")
    quantity.fill("10")
    quantity.press("Tab")
    expect(page.locator("#t-subtotal")).to_have_text("999.00")
    expect(page.locator("#t-delivery")).to_have_text("0.00")


# TC-17, CA-5
def test_cart_is_kept_after_refresh(page: Page):
    page.goto("/")
    add_to_cart(page, "Notebook pack")
    page.reload()
    expect(page.get_by_role("link", name="Cart (1)")).to_be_visible()
