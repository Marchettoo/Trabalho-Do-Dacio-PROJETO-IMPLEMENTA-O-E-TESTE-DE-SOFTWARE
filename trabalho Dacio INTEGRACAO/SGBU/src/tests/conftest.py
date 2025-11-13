# src/tests/conftest.py
import os
import pickle
import pytest

CACHE_DIR = ".pytest_cache"
DB_USERS = os.path.join(CACHE_DIR, "db_users.pkl")
DB_BOOKS = os.path.join(CACHE_DIR, "db_books.pkl")
DB_LOANS = os.path.join(CACHE_DIR, "db_loans.pkl")

@pytest.fixture(scope="session", autouse=True)
def clean_cache():
    """Apaga o cache antes de cada execução dos testes."""
    if os.path.exists(CACHE_DIR):
        for file in os.listdir(CACHE_DIR):
            if file.endswith(".pkl"):
                os.remove(os.path.join(CACHE_DIR, file))
    os.makedirs(CACHE_DIR, exist_ok=True)
    yield
    # Limpa novamente após todos os testes
    for file in os.listdir(CACHE_DIR):
        if file.endswith(".pkl"):
            os.remove(os.path.join(CACHE_DIR, file))

@pytest.fixture
def user_cache():
    """Cria e limpa o cache de usuários"""
    data = []
    with open(DB_USERS, "wb") as f:
        pickle.dump(data, f)
    yield data
    os.remove(DB_USERS)

@pytest.fixture
def book_cache():
    """Cria e limpa o cache de livros"""
    data = []
    with open(DB_BOOKS, "wb") as f:
        pickle.dump(data, f)
    yield data
    os.remove(DB_BOOKS)

@pytest.fixture
def loan_cache():
    """Cria e limpa o cache de empréstimos"""
    data = []
    with open(DB_LOANS, "wb") as f:
        pickle.dump(data, f)
    yield data
    os.remove(DB_LOANS)
