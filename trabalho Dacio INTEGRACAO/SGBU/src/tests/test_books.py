import pytest
import os
from src.sgbu.books import Book
from src.sgbu.db import db

CACHE_FILE = ".pytest_cache/db_books.pkl"

@pytest.fixture(autouse=True)
def clear_cache():
    if os.path.exists(CACHE_FILE):
        os.remove(CACHE_FILE)
    yield
    if os.path.exists(CACHE_FILE):
        os.remove(CACHE_FILE)

def test_add_book():
    livro = Book.adicionarLivro("O Hobbit", ["Tolkien"], "1234567890", 1937, 2, 2)
    db.add_book(livro)
    assert db.get_book("1234567890").titulo == "O Hobbit"

def test_remove_book():
    livro = Book.adicionarLivro("O Nome do Vento", ["Patrick"], "9876543210", 2007, 1, 1)
    db.add_book(livro)
    db.remove_book("9876543210")
    assert db.get_book("9876543210") is None

def test_loan_decreases_copies():
    livro = Book.adicionarLivro("Good Omens", ["Gaiman", "Pratchett"], "5555555555", 1990, 5, 5)
    livro.emprestarLivro()
    assert livro.copiasDisponiveis == 4

def test_return_increases_copies():
    livro = Book.adicionarLivro("Devolução", ["Autor"], "6666666666", 2000, 3, 1)
    livro.devolverLivro()
    assert livro.copiasDisponiveis == 2
