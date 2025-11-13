# src/sgbu/db.py
from typing import List, Optional
from .models import User, Book, Loan
from datetime import datetime
import uuid
from pathlib import Path
import pickle

CACHE_DIR = Path(".pytest_cache")

class DatabaseManager:
    def __init__(self):
        self.users: List[User] = []
        self.books: List[Book] = []
        self.loans: List[Loan] = []
        self._seed_sample()

    def _seed_sample(self):
        if not self.users:
            self.users.extend([
                User(id="1", nome="João Silva", matricula="12345", tipo="ALUNO", email="joao@email.com"),
                User(id="2", nome="Maria Santos", matricula="67890", tipo="PROFESSOR"),
            ])
        if not self.books:
            self.books.extend([
                Book(id="b1", titulo="1984", autores=["George Orwell"], isbn="9780451524935", ano=1949, copiasTotal=2, copiasDisponiveis=2),
                Book(id="b2", titulo="Dom Casmurro", autores=["Machado de Assis"], isbn="9788525410277", ano=1899, copiasTotal=1, copiasDisponiveis=0),
            ])

    # --- Users ---
    def add_user(self, user: User):
        self.users.append(user)
        return user.id

    def list_users(self):
        return self.users.copy()

    def find_user_by_id(self, uid: str) -> Optional[User]:
        return next((u for u in self.users if u.id == uid), None)

    def find_user_by_matricula(self, matricula: str) -> Optional[User]:
        return next((u for u in self.users if u.matricula == matricula), None)

    def update_user(self, uid: str, **kwargs) -> bool:
        u = self.find_user_by_id(uid)
        if not u:
            return False
        for k, v in kwargs.items():
            if hasattr(u, k) and v is not None:
                setattr(u, k, v)
        return True

    def delete_user(self, uid: str) -> bool:
        u = self.find_user_by_id(uid)
        if not u:
            return False
        # opcional: impedir remoção se usuário tem empréstimos ativos
        active = [l for l in self.loans if l.user_id == uid and l.status == "active"]
        if active:
            return False
        self.users.remove(u)
        return True

    # --- Books ---
    def add_book(self, book: Book):
        self.books.append(book)
        return book.id

    def list_books(self):
        return self.books.copy()

    def find_book_by_id(self, bid: str) -> Optional[Book]:
        # suporta id exato (b1) ou '1' -> b1
        b = next((b for b in self.books if b.id == bid), None)
        if b:
            return b
        # tentar aceitar '1' como 'b1'
        if not bid.startswith("b"):
            return next((b for b in self.books if b.id == f"b{bid}"), None)
        return None

    def find_book_by_isbn(self, isbn: str) -> Optional[Book]:
        return next((b for b in self.books if b.isbn == isbn), None)

    def update_book(self, bid: str, **kwargs) -> bool:
        b = self.find_book_by_id(bid)
        if not b:
            return False
        for k, v in kwargs.items():
            if v is not None and hasattr(b, k):
                setattr(b, k, v)
        # Ajustar status baseado nas cópias
        b.status = "DISPONIVEL" if b.copiasDisponiveis > 0 else "INDISPONIVEL"
        return True

    def delete_book(self, bid: str) -> bool:
        b = self.find_book_by_id(bid)
        if not b:
            return False
        # impedir remoção se houver empréstimos ativos para este livro
        active = [l for l in self.loans if l.book_id == b.id and l.status == "active"]
        if active:
            return False
        self.books.remove(b)
        return True

    def get_available_books(self):
        return [b for b in self.books if b.copiasDisponiveis > 0]

    # marca livro como emprestado (reduz cópiasDisponiveis)
    def mark_loaned(self, bid: str) -> bool:
        b = self.find_book_by_id(bid)
        if not b or b.copiasDisponiveis <= 0:
            return False
        b.copiasDisponiveis -= 1
        b.status = "DISPONIVEL" if b.copiasDisponiveis > 0 else "INDISPONIVEL"
        return True

    # marca livro como disponível (aumenta cópiasDisponiveis até copiasTotal)
    def mark_available(self, bid: str) -> bool:
        b = self.find_book_by_id(bid)
        if not b:
            return False
        if b.copiasDisponiveis < b.copiasTotal:
            b.copiasDisponiveis += 1
        b.status = "DISPONIVEL" if b.copiasDisponiveis > 0 else "INDISPONIVEL"
        return True

    # --- Loans ---
    def add_loan(self, user_id: str, book_id: str):
        loan_id = str(uuid.uuid4())
        loan = Loan(id=loan_id,
                    user_id=user_id,
                    book_id=book_id,
                    loan_date=datetime.now().isoformat(),
                    return_date=None,
                    status="active")
        self.loans.append(loan)
        return loan

    def list_loans(self):
        return self.loans.copy()

    def find_loan(self, loan_id: str) -> Optional[Loan]:
        return next((l for l in self.loans if l.id == loan_id), None)

    def set_return(self, loan_id: str):
        loan = self.find_loan(loan_id)
        if not loan:
            return False
        if loan.status == "returned":
            return False
        loan.return_date = datetime.now().isoformat()
        loan.status = "returned"
        # marcar livro disponível
        self.mark_available(loan.book_id)
        return True

    # ----- Cache helpers (para testes) -----
    def save_cache(self, filename: str, obj):
        CACHE_DIR.mkdir(exist_ok=True)
        with open(CACHE_DIR / filename, "wb") as f:
            pickle.dump(obj, f)

    def load_cache(self, filename: str):
        p = CACHE_DIR / filename
        if p.exists():
            with open(p, "rb") as f:
                return pickle.load(f)
        return None

# singleton
db = DatabaseManager()
