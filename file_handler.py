import json
from book import Book


def save_books(books, filename="books.json"):
    data = []

    for book in books:
        data.append(book.to_dict())

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


def load_books(filename="books.json"):
    try:
        with open(filename, "r") as file:
            data = json.load(file)

        books = []

        for item in data:
            books.append(Book.from_dict(item))

        return books

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []