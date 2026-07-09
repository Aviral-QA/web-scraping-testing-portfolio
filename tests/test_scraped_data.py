import csv
import pytest

CSV_PATH = "data/books.csv"


@pytest.fixture(scope="module")
def books_data():
    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def test_scraped_at_least_one_book(books_data):
    assert len(books_data) > 0


def test_no_empty_titles(books_data):
    for book in books_data:
        assert book["title"].strip() != ""


def test_prices_are_valid_numbers(books_data):
    for book in books_data:
        price = float(book["price"])
        assert price > 0


def test_ratings_within_valid_range(books_data):
    for book in books_data:
        rating = int(book["rating"])
        assert 1 <= rating <= 5


def test_availability_field_not_empty(books_data):
    for book in books_data:
        assert book["availability"].strip() != ""


def test_no_duplicate_titles(books_data):
    titles = [book["title"] for book in books_data]
    assert len(titles) == len(set(titles))