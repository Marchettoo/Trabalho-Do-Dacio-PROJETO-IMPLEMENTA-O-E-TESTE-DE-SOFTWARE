import pytest
import os
from src.sgbu.db import db
from src.sgbu.models import User

CACHE_FILE = ".pytest_cache/db_users.pkl"

@pytest.fixture(autouse=True)
def clear_cache():
    # Apaga o cache antes e depois de cada teste
    if os.path.exists(CACHE_FILE):
        os.remove(CACHE_FILE)
    yield
    if os.path.exists(CACHE_FILE):
        os.remove(CACHE_FILE)

def test_create_user():
    user = User(id="1", nome="Gabriel", matricula="123", tipo="Estudante", email="gabriel@test.com")
    db.add_user(user)
    assert db.get_user("1").nome == "Gabriel"

def test_update_user():
    user = User(id="2", nome="Maria", matricula="234", tipo="Professor", email="maria@test.com")
    db.add_user(user)
    user.nome = "Maria Silva"
    db.update_user(user)
    assert db.get_user("2").nome == "Maria Silva"

def test_list_users():
    db.add_user(User(id="3", nome="João", matricula="345", tipo="Aluno", email="joao@test.com"))
    users = db.list_users()
    assert len(users) == 1

def test_remove_user():
    db.add_user(User(id="4", nome="Ana", matricula="456", tipo="Aluno", email="ana@test.com"))
    db.remove_user("4")
    assert db.get_user("4") is None
