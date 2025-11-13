import pytest
from datetime import datetime
from src.sgbu.loans import Loan
from src.sgbu.db import db
from src.sgbu.books import Book
from src.sgbu.models import User

CACHE_FILE = ".pytest_cache/db_loans.pkl"

@pytest.fixture(autouse=True)
def clear_cache():
    import os
    if os.path.exists(CACHE_FILE):
        os.remove(CACHE_FILE)
    yield
    if os.path.exists(CACHE_FILE):
        os.remove(CACHE_FILE)

def test_create_loan():
    user = User(id="1", nome="Gabriel", matricula="123", tipo="Estudante", email="gabriel@test.com")
    livro = Book.adicionarLivro("O Hobbit", ["Tolkien"], "1234567890", 1937, 2, 2)
    db.add_user(user)
    db.add_book(livro)

    loan = Loan(id="l1", user_id=user.id, book_id=livro.ISBN, loan_date=datetime.now())
    db.add_loan(loan)

    assert db.get_loan("l1").book_id == "1234567890"
