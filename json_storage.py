import json
from library import Book
def load_books():
    with open("data.json", "r") as json_file:
        data = json.load(json_file)
        books = []
        for item in data:
            books.append(Book(item["title"], item["author"], item["year"]))
        return books

def add_book(book):
    with open("data.json", "r") as json_file:
        data = json.load(json_file)
    if not any(item["title"].lower() == book["title"].lower() for item in data):
        data.append({
            "title": book["title"],
            "author": book["author"],
            "year": book["year"]
        })
    with open("data.json", "w") as f:
        json.dump(data, f, indent=4)


def remove_book(book_title):
    with open("data.json", "r") as json_file:
        data = json.load(json_file)

    for item in data:
        if item["title"].lower() == book_title.lower():
            data.remove(item)
            break

    with open("data.json", "w") as f:
        json.dump(data, f, indent=4)