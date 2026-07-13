class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f" '{book}' added to library.")

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(f" '{book}' removed from library.")
        else:
            print(" Book not found.")

    def issue_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(f" '{book}' issued to user.")
        else:
            print(" Book not available.")

    def return_book(self, book):
        self.books.append(book)
        print(f" '{book}' returned to library.")

    def display_books(self):
        print(" Available books:", self.books)


# Example usage
lib = Library()
lib.add_book("Python Basics")
lib.add_book("Data Science Handbook")
lib.display_books()
lib.issue_book("Python Basics")
lib.display_books()
lib.return_book("Python Basics")
lib.display_books()
