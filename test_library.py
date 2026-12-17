import pytest

from library import Book, Library


@pytest.fixture
def lib():
    library = Library()
    library.add_book(Book("Dune", "Frank Herbert", 1965))
    return library

# A fixture prepares something that tests need.

# Imagine you want to test removing a book.

# Instead of creating a library and adding Dune manually every time, you create a fixture that does this automatically.

# Whenever a test requests lib, pytest provides the prepared library


@pytest.mark.parametrize("number, message", [     
    (0, "The library is empty."),
    (1, "There are 1 book(s)"),
    (3, "There are 3 book(s)"),
])

#   Instead of writing three separate tests, we write one test that runs three times with different inputs.

def test_count_books(number, message, capsys):
    library = Library()

    for i in range(number):
        library.add_book(Book(f"Book {i}", "Author", 2000))

    library.count_books()

    assert message in capsys.readouterr().out


@pytest.mark.parametrize("title", ["Dune", "dune", "DUNE", "DuNe"])
def test_find_book_ignores_case(lib, title, capsys):
    lib.find_book(title)

    assert "Found: Dune" in capsys.readouterr().out

#     We test four different variations of the same title.

# Why?

# Because searching for:
# - Dune
# - dune
# - DUNE
# - DuNe
# Should produce the same result.

# This tests case-insensitive searching.


def test_remove_book(lib):
    lib.remove_book("Dune")

    assert lib.books == []

#     What happens?
# 1. The fixture creates a library containing Dune.
# 2. We remove Dune.
# 3. We check whether the books list is empty.
# If the list is empty, the test passes.


def test_remove_missing_book_keeps_list(lib, capsys):
    lib.remove_book("Emma")

    assert len(lib.books) == 1
    assert "not found" in capsys.readouterr().out

#     What are we checking?

# Imagine your library contains Dune.

# You try to remove Emma, which doesn't exist.

# The program should:
# - Keep Dune in the library.
# - Display a message indicating that the book wasn't found.
# This test checks both behaviors.


def test_search_books(lib):
    assert [book.title for book in lib.search_books("du")] == ["Dune"]

#     Here we're testing it.

# We search for du.

# Since the library contains Dune, the expected result is:
# ["Dune"]

def test_duplicate_title_is_not_added(lib):
    lib.add_book(Book("dune", "Frank Herbert", 1965))
    assert len(lib.books) == 1

@pytest.mark.parametrize("title", ["", "   "])
def test_blank_title_is_not_added(lib, title):
    lib.add_book(Book(title, "Unknown Author", 2025))
    assert len(lib.books) == 1