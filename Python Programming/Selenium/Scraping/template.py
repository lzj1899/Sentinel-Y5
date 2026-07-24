import csv

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager


START_URL = "https://books.toscrape.com/"
OUTPUT_FILE = "books.csv"


def create_driver():
    """Create and return a Chrome WebDriver."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    return driver


def clean_rating(class_name):
    """Convert a class value such as 'star-rating Three' into 'Three'."""
    # TODO: Split the class name and return the rating word.
    return ""


def scrape_current_page(driver):
    """Scrape book data from the current page."""
    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "article.product_pod")))

    books_data = []
    books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

    for book in books:
        # TODO: Extract title from the title attribute of "h3 a".
        title = ""

        # TODO: Extract price text.
        price = ""

        # TODO: Extract availability text.
        availability = ""

        # TODO: Extract and clean the rating class.
        rating = ""

        books_data.append(
            {
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating,
            }
        )

    return books_data


def go_to_next_page(driver):
    """Go to the next results page. Return True if a next page exists."""
    # TODO: Find the next button.
    # TODO: If it exists, click it and return True.
    # TODO: If it does not exist, return False.
    return False


def save_to_csv(books_data, filename):
    """Save scraped book data to a CSV file."""
    fieldnames = ["title", "price", "availability", "rating"]

    # TODO: Open the CSV file and write the rows.


def main():
    driver = create_driver()
    all_books = []

    try:
        driver.get(START_URL)

        # TODO: Change this to scrape more pages.
        pages_to_scrape = 1

        for page_number in range(pages_to_scrape):
            print(f"Scraping page {page_number + 1}...")

            # TODO: Scrape the current page and add the result to all_books.

            # TODO: Move to the next page unless this is the final page.

        save_to_csv(all_books, OUTPUT_FILE)
        print(f"Saved {len(all_books)} books to {OUTPUT_FILE}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
