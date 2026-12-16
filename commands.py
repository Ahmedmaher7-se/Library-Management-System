from library import Book
from json_storage import add_book as add_book_to_json, remove_book as remove_book_from_json

def add(lib):
    title = input("Enter title: ")
    author = input("Enter author: ")
    year = input("Enter year: ")
    while not year.isdecimal():
        year = input("Year must be a number. Enter year: ")    # week 3
    year = int(year)
    book = Book(title, author, year)

    lib.add_book(book)

    add_book_to_json({
        "title": title,
        "author": author,
        "year": year
    })

def show(lib):
    lib.show_books()


def find(lib):
    lib.find_book(input("Enter book title: "))


def remove(lib):
    title = input("Enter book title: ")
    lib.remove_book(title)
    remove_book_from_json(title)

def count(lib):
    lib.count_books()

def help(lib):
    lib.help()

def filter(lib):
    filter_by = input(
        "Which filter you want: by author name of author(write 'author') or  year of book(write 'year')?").lower()
    if filter_by == "author":
        lib.filter_by(input("Enter author name: "), filter_by)
    elif filter_by == "year":
        lib.filter_by(int(input("Enter year of book: ")), filter_by)
    else:
        print("Invalid input")

def sort(lib):
    sort_by = input("Which sort you want: 'title' or 'year'?")
    if sort_by == "title" or sort_by == "year":
        lib.sort_by(sort_by)
    else:
        print("Invalid input")

commands = {
    "add": add,
    "show": show,
    "find": find,
    "remove": remove,
    "count": count,
    "help": help,
    "filter": filter,
    "sort": sort
}
