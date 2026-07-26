from file_handler import save_books, load_books


class Library:
    def __init__(self):
        self.books = load_books()

    def add_book(self, book):
        for existing_book in self.books:
            if existing_book.book_id == book.book_id:
                print("Book ID already exists.")
                return

        self.books.append(book)
        save_books(self.books)
        print(f'"{book.title}" added successfully.')

    def view_books(self):
        if not self.books:
            print("No books available.")
            return

        print("\n===== Library Books =====")

        for book in self.books:
            print(book)
            print("-" * 30)

    def search_book(self, keyword):
        found = False

        for book in self.books:
            if (
                keyword.lower() in book.title.lower()
                or keyword.lower() in book.author.lower()
            ):
                print(book)
                print("-" * 30)
                found = True

        if not found:
            print("Book not found.")

    def borrow_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if book.is_available:
                    book.is_available = False
                    save_books(self.books)
                    print("Book borrowed successfully.")
                else:
                    print("Book is already borrowed.")
                return

        print("Book not found.")

    def return_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if not book.is_available:
                    book.is_available = True
                    save_books(self.books)
                    print("Book returned successfully.")
                else:
                    print("Book was not borrowed.")
                return

        print("Book not found.")

    def delete_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                self.books.remove(book)
                save_books(self.books)
                print("Book deleted successfully.")
                return

        print("Book not found.")