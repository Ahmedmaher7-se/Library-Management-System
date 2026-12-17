class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"{self.title} — {self.author} ({self.year})"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        if not book.title.strip():
           print("Book title cannot be empty.")
           return

        if any(b.title.lower() == book.title.lower() for b in self.books):
          print(f"Book '{book.title}' already exists.")
          return

        self.books.append(book)
        print("Book added successfully!")
        
    def remove_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                self.books.remove(book)
                print(f"Book '{title}' has been removed.")
                return
        print(f"Book '{title}' not found.")

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                print(f"Found: {book}")
                return
        print(f"Book '{title}' not found.")

    def search_books(self, word):
        return [book for book in self.books if word.lower() in book.title.lower()]    

    def show_books(self):
        if not self.books:
            print("The library is empty.")
        else:
            print("Library collection:")
            for book in self.books:
                print(book)

    def count_books(self):
        count = len(self.books)
        if count == 0:
            print("The library is empty.")
        else:
            print(f"There are {count} book(s) in the library.")

    def filter_by(self, filter_value, filter_by):
        if filter_by not in ["author", "year"]:
            print("Invalid filter field. Use 'title', 'author' or 'year'.")
            return

        filter_list = list(
            filter(lambda book: str(getattr(book, filter_by)).lower() == str(filter_value).lower(), self.books))
        if filter_list:
            print("Filtered books:")
            for book in filter_list:
                print(book)
        else:
            print("No books found with that filter.")

    def sort_by(self, sort_by):
        if sort_by not in ["title", "year"]:
            print("Invalid sort field. Use 'title' or 'year'.")
            return
        sorted_arr = sorted(
            self.books,
            key=lambda book: getattr(book, sort_by).lower() if isinstance(getattr(book, sort_by), str) else getattr(
                book, sort_by)
        )
        for book in sorted_arr:
            print(book)

    def help(self):
        print("""
Available commands:
add — add a new book
show — show all books
find — find a book by title
remove — remove a book by title
count — count books in the library
help — show this help menu
exit — exit the program
sort — sort books by title or year
filter — filter books by author or year
""")
