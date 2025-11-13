# src/sgbu/loans.py
from flask import Blueprint, jsonify, request
from ..db import db

bp = Blueprint("loans", __name__, url_prefix="/loans")

class LoanError(Exception):
    pass

class LoanService:
    def __init__(self, db):
        self.db = db
        self.max_active = 2

    def _validate_user(self, user_id: str):
        user = self.db.find_user_by_id(user_id)
        if not user or user.status != "ATIVO":
            raise LoanError("Usuário inválido ou inativo")

    def _validate_book(self, book_id: str):
        book = self.db.find_book_by_id(book_id)
        if not book or book.copiasDisponiveis <= 0:
            raise LoanError("Livro inválido ou indisponível")

    def _validate_limit(self, user_id: str):
        active = [l for l in self.db.list_loans() if l.user_id == user_id and l.status == "active"]
        if len(active) >= self.max_active:
            raise LoanError("Limite de empréstimos ativos atingido")

    def loan_book(self, user_id: str, book_id: str):
        self._validate_user(user_id)
        self._validate_book(book_id)
        self._validate_limit(user_id)

        # marca no catálogo
        if not self.db.mark_loaned(book_id):
            raise LoanError("Não foi possível marcar o livro como emprestado")
        # cria registro de empréstimo
        loan = self.db.add_loan(user_id, book_id)
        return loan

    def return_book(self, loan_id: str):
        # verifica existência
        loan = self.db.find_loan(loan_id)
        if not loan:
            raise LoanError("Empréstimo inexistente")
        if loan.status == "returned":
            raise LoanError("Empréstimo já devolvido")

        ok = self.db.set_return(loan_id)
        if not ok:
            raise LoanError("Falha na devolução")
        return self.db.find_loan(loan_id)

service = LoanService(db)

@bp.route("/", methods=["GET"])
def list_loans():
    return jsonify([l.to_dict() for l in db.list_loans()])

@bp.route("/loan", methods=["POST"])
def create_loan():
    data = request.json or request.form
    user_id = data.get("user_id")
    book_id = data.get("book_id")
    try:
        loan = service.loan_book(user_id, book_id)
        return jsonify(loan.to_dict())
    except LoanError as e:
        return jsonify({"error": str(e)}), 400

@bp.route("/<loan_id>/return", methods=["POST"])
def return_loan(loan_id):
    try:
        loan = service.return_book(loan_id)
        return jsonify(loan.to_dict())
    except LoanError as e:
        return jsonify({"error": str(e)}), 400
