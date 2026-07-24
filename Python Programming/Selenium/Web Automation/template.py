from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager


LOGIN_URL = "https://the-internet.herokuapp.com/login"


def create_driver():
    """Create and return a Chrome WebDriver."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    return driver


def login(driver, username, password):
    """Fill in the login form and submit it."""
    wait = WebDriverWait(driver, 10)

    username_input = wait.until(EC.visibility_of_element_located((By.ID, "username")))
    password_input = driver.find_element(By.ID, "password")

    # TODO: Clear both fields before typing.

    # TODO: Type the username and password.

    # TODO: Click the login button.


def test_invalid_login(driver):
    """Check that an invalid login shows an error message."""
    driver.get(LOGIN_URL)

    # TODO: Call login() with an invalid username and password.

    wait = WebDriverWait(driver, 10)

    # TODO: Get the flash message text.
    message = ""

    # TODO: Assert that the message contains "Your username is invalid!"
    print("Invalid login message:", message)


def test_valid_login(driver):
    """Check that a valid login reaches the secure area."""
    driver.get(LOGIN_URL)

    # TODO: Call login() with:
    # username: tomsmith
    # password: SuperSecretPassword!

    wait = WebDriverWait(driver, 10)

    # TODO: Wait until the page heading is visible.
    heading = ""

    # TODO: Assert that the heading contains "Secure Area".

    # TODO: Assert that the success flash message contains "You logged into a secure area!"

    # TODO: Click the Logout button.

    # TODO: Assert that the browser returns to the login page.
    print("Valid login heading:", heading)


def main():
    driver = create_driver()

    try:
        test_invalid_login(driver)
        test_valid_login(driver)
        print("All web automation checks passed.")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
