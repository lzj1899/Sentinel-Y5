# Lab: Web Scraping with Selenium

## Objective

In this lab, you will use Python and Selenium to scrape book information from a practice e-commerce website and save the result to a CSV file.

This exercise focuses on:

- Finding repeated elements on a web page.
- Extracting text and attributes.
- Storing scraped data in dictionaries.
- Writing data to a CSV file.
- Handling simple pagination.

## Website

Use this practice website:

https://books.toscrape.com/

## Files

- `template.py` - student version with TODO sections
- `answer.py` - completed reference answer
- `books.csv` - generated after running the script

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

## Data to Scrape

For each book, collect:

| Field | Description |
| --- | --- |
| `title` | Book title from the link's `title` attribute |
| `price` | Book price |
| `availability` | Stock status |
| `rating` | Star rating, such as `One`, `Two`, `Three`, `Four`, or `Five` |

Example output:

```python
{
    "title": "A Light in the Attic",
    "price": "£51.77",
    "availability": "In stock",
    "rating": "Three"
}
```

## Task 1: Scrape One Page

Complete `scrape_current_page()`.

Your code should:

1. Find all book cards using:

```python
article.product_pod
```

2. Loop through each book card.
3. Extract the title, price, availability, and rating.
4. Store each book as a dictionary.
5. Return the list of dictionaries.

Useful selectors:

```python
"h3 a"
".price_color"
".availability"
"p.star-rating"
```

## Task 2: Clean the Rating

Complete `clean_rating()`.

The rating is stored in a class attribute:

```text
star-rating Three
```

Your function should return only:

```text
Three
```

## Task 3: Save to CSV

Complete `save_to_csv()`.

The CSV file should contain these columns:

```text
title, price, availability, rating
```

## Task 4: Scrape Multiple Pages

Complete `go_to_next_page()` and update `pages_to_scrape`.

Use this selector for the next page link:

```python
"li.next a"
```

Recommended target:

```python
pages_to_scrape = 3
```

Since each page contains 20 books, scraping 3 pages should produce 60 rows.

## Hints

Get text from an element:

```python
price = element.text
```

Get an attribute from an element:

```python
title = element.get_attribute("title")
```

Add one dictionary to a list:

```python
books_data.append({
    "title": title,
    "price": price,
    "availability": availability,
    "rating": rating,
})
```

Write dictionaries to CSV:

```python
writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
writer.writeheader()
writer.writerows(books_data)
```

## Discussion

Selenium is useful for scraping pages that require browser interaction or JavaScript rendering. For simple static pages, libraries such as `requests` and `BeautifulSoup` are often faster and lighter.

Always scrape responsibly:

- Use practice websites or websites where you have permission.
- Avoid sending too many requests too quickly.
- Respect a website's terms of use.
