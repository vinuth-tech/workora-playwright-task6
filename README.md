# Browser tests for the demo shop

Automated browser tests for a made-up demo shop, written in Python with Playwright and pytest. Written for the Workora Software Testing internship, Task 6. The rules come from requirements.md in the testing practice pack.

## What is in this repository

| File | What it is |
|:--------------------|:-------------------------------------------------------------|
| test_shop.py | The browser tests |
| pytest.ini | Settings: the shop's address, and a screenshot of every failed test |
| requirements.txt | The package the tests need |
| run-results.png | A screenshot of a test run |

## How to run the tests

1. Serve the demo shop. In the demo-shop folder: `python -m http.server 8000 --bind 127.0.0.1`
2. In a second terminal, in this folder, make and turn on a virtual environment: `python -m venv .venv`, then `.venv\Scripts\activate` (Windows)
3. Install: `python -m pip install -r requirements.txt`, then `python -m playwright install chromium`
4. Run the tests: `python -m pytest -v`
5. To watch the browser while the tests run: `python -m pytest --headed --slowmo 500`

## The tests

| Test | Task 1 test case | Rule | Result | Bug it found |
|:------------------------------------------------|:-------|:-----------|:--------|:--------------|
| test_adding_a_product_twice_makes_one_line_of_two | Model test | CA-1, CA-4 | Passed | None |
| test_valid_signup_welcomes_and_clears_passwords | TC-11 | SU-8 | Failed | Message says "Acount" |
| test_password_of_7_characters_is_refused | TC-06 | SU-4 | Failed | 7 characters are accepted |
| test_quantity_of_11_is_refused | TC-13 | CA-2 | Failed | Quantity 11 is accepted |
| test_delivery_is_free_at_exactly_999 | TC-43 | PR-6 | Failed | 49.00 delivery charged at 999.00 |
| test_cart_is_kept_after_refresh | TC-17 | CA-5 | Failed | Cart is empty after refresh |

## Run results

- Date of the run: 23 December 2026 (run by Claude, an AI assistant, on Linux with headless Chromium)
- Tests passed, out of how many: 1 out of 6 (the 5 failures are real bugs in the shop)
- How long the run took: 29.38 seconds

![Test run](run-results.png)

## What the automated tests catch

They catch rules with one clear right answer: wrong messages, limits that are off by one, wrong delivery charges and a cart that is lost after refresh. They can be run again after every change in a short time.

## What is still better checked by a person

Some checks still need a person: whether the page looks right and is easy to read, whether an error message makes sense to a customer, how it feels with a screen reader or only a keyboard, and exploring for problems that nobody has written a test for.
