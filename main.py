from book import Book
from library import Library

library = Library()

while True:
    print("\n====================================")
    print(" Welcome to Library Management App ")
    print("====================================")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        try:
            book_id = int(input("Enter Book ID: "))
        except ValueError:
            print("Book ID must be a number.")
            continue

        title = input("Enter Book Title: ").strip()
        author = input("Enter Author Name: ").strip()

        if not title or not author:
            print("Title and Author cannot be empty.")
            continue

        library.add_book(Book(book_id, title, author))

    elif choice == "2":
        library.view_books()

    elif choice == "3":
        keyword = input("Enter Title or Author: ").strip()

        if not keyword:
            print("Please enter something to search.")
            continue

        library.search_book(keyword)

    elif choice == "4":
        try:
            book_id = int(input("Enter Book ID: "))
            library.borrow_book(book_id)
        except ValueError:
            print("Book ID must be a number.")

    elif choice == "5":
        try:
            book_id = int(input("Enter Book ID: "))
            library.return_book(book_id)
        except ValueError:
            print("Book ID must be a number.")

    elif choice == "6":
        try:
            book_id = int(input("Enter Book ID: "))
            library.delete_book(book_id)
        except ValueError:
            print("Book ID must be a number.")

    elif choice == "7":
        print("\nThank you for using Library Management System.")
        print("Goodbye! 👋")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 7.")