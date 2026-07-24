# Lab: Web Automation Functional Testing with Selenium

## Objective

In this lab, you will use Python and Selenium to automate a login workflow and check whether the web application behaves correctly.

This exercise represents a common functional testing task:

- Open a web page.
- Fill in a form.
- Click a button.
- Verify the expected result.

## Website

Use this practice website:

https://the-internet.herokuapp.com/login

Valid login details:

```text
Username: tomsmith
Password: SuperSecretPassword!
```

## Files

- `template.py` - student version with TODO sections
- `answer.py` - completed reference answer

## Setup

Install the required packages:

```bash
pip install selenium webdriver-manager
```

Run the template:

```bash
python template.py
```

Run the answer:

```bash
python answer.py
```

## Task 1: Invalid Login Test

Complete `test_invalid_login()`.

Your code should:

1. Open the login page.
2. Enter an invalid username.
3. Enter an invalid password.
4. Click the login button.
5. Read the flash message.
6. Confirm that the message contains:

```text
Your username is invalid!
```

## Task 2: Valid Login Test

Complete `test_valid_login()`.

Your code should:

1. Open the login page.
2. Enter the valid username and password.
3. Click the login button.
4. Confirm that the page heading contains:

```text
Secure Area
```

5. Confirm that the success message contains:

```text
You logged into a secure area!
```

6. Click the logout button.
7. Confirm that the browser returns to the login page.

## Hints

Use `WebDriverWait` to wait for elements before interacting with them.

Useful Selenium methods:

```python
driver.get(url)
driver.find_element(By.ID, "username")
element.clear()
element.send_keys("text")
element.click()
element.text
```

Useful assertion example:

```python
assert "Secure Area" in heading
```

## Extension Challenge

Convert the script into a `pytest` test file with two tests:

```python
def test_invalid_login():
    ...

def test_valid_login():
    ...
```

Then run:

```bash
pytest
```
