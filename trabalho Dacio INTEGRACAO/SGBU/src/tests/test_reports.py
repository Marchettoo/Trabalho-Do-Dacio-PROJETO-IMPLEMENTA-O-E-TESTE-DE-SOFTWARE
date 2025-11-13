import pytest
from datetime import datetime
from src.sgbu.reports import ReportService
from src.sgbu.db import db
from src.sgbu.books import Book
from src.sgbu.models import User
from src.sgbu.loans import Loan

CACHE_FILE = ".pytest_cache/db_reports.pkl"

@pytest.fixture(autouse=True)
def clear_cache():
    import os
    if os.path.exists(CACHE_FILE):
        os.remove(CACHE_FILE)
    yield
    if os.path.exists(CACHE_FILE):
        os.remove(CACHE_FILE)

def test_most_borrowed_books():
    livro = Book.adicionarLivro("O Hobbit", ["Tolkien"], "1234567890", 1937, 2, 2)
    db.add_book(livro)
    loans = [
        Loan("1", "u1", "1234567890", datetime.now()),
        Loan("2", "u2", "1234567890", datetime.now())
    ]
    for l in loans:
        db.add_loan(l)
    service = ReportService()
    result = service.get_most_borrowed_books(db.list_loans(), db.list_books())
    assert result[0]["title"] == "O Hobbit"
    assert result[0]["loan_count"] == 2

def test_most_active_users():
    user1 = User("u1", "Gabriel", "123", "Estudante", "gabriel@test.com")
    user2 = User("u2", "Maria", "124", "Aluno", "maria@test.com")
    db.add_user(user1)
    db.add_user(user2)
    loans = [
        Loan("1", "u1", "b1", datetime.now()),
        Loan("2", "u1", "b2", datetime.now()),
        Loan("3", "u2", "b1", datetime.now())
    ]
    for l in loans:
        db.add_loan(l)
    service = ReportService()
    result = service.get_most_active_users(db.list_loans(), db.list_users())
    assert result[0]["name"] == "Gabriel"
    assert result[0]["loan_count"] == 2
