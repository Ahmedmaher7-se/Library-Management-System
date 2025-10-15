from library import Library
from commands import commands
from json_storage import load_books

lib = Library()

for book in load_books():
    lib.add_book(book)

while True:
    command = input("Enter command: ").lower()
    if command == "exit":
        break
    elif command in commands:
        commands[command](lib)
    else:
        print("Unknown command, please try again.")
        commands["help"](lib)



