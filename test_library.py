import pytest

from library import Book, Library


@pytest.fixture
def lib():
    library = Library()
    library.add_book(Book("Dune", "Frank Herbert", 1965))
    return library


@pytest.mark.parametrize("number, message", [
    (0, "The library is empty."),
    (1, "There are 1 book(s)"),
    (3, "There are 3 book(s)"),
])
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


def test_remove_book(lib):
    lib.remove_book("Dune")

    assert lib.books == []


def test_remove_missing_book_keeps_list(lib, capsys):
    lib.remove_book("Emma")

    assert len(lib.books) == 1
    assert "not found" in capsys.readouterr().out


def test_search_books(lib):
    assert [book.title for book in lib.search_books("du")] == ["Dune"]