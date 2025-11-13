# src/sgbu/reports.py
from flask import Blueprint, jsonify, request
from collections import Counter
from ..db import db

bp = Blueprint("reports", __name__, url_prefix="/reports")

class ReportService:
    def get_most_borrowed_books(self, loans: list, books: list = None):
        """
        loans: lista de dicts (loan.to_dict())
        books: lista de dicts (book.to_dict())
        retorna: lista ordenada por número de empréstimos (desc)
        """
        if not loans:
            return []
        books_map = {b["id"]: b for b in (books or [])}
        counts = Counter(l["book_id"] for l in loans)
        result = []
        for book_id, cnt in counts.most_common():
            if book_id in books_map:
                b = books_map[book_id]
                result.append({
                    "title": b.get("titulo"),
                    "author": ", ".join(b.get("autores") or []),
                    "loan_count": cnt,
                    "book_id": book_id
                })
            else:
                result.append({"book_id": book_id, "loan_count": cnt})
        return result

    def get_most_active_users(self, loans: list, users: list = None):
        """
        loans: lista de dicts
        users: lista de dicts
        retorna: lista ordenada por número de empréstimos (desc)
        """
        if not loans:
            return []
        users_map = {u["id"]: u for u in (users or [])}
        counts = Counter(l["user_id"] for l in loans)
        result = []
        for user_id, cnt in counts.most_common():
            if user_id in users_map:
                u = users_map[user_id]
                result.append({
                    "name": u.get("nome"),
                    "email": u.get("email"),
                    "type": u.get("tipo"),
                    "loan_count": cnt,
                    "user_id": user_id
                })
            else:
                result.append({"user_id": user_id, "loan_count": cnt})
        return result

report_service = ReportService()

@bp.route("/books", methods=["GET"])
def books_report():
    """
    Consulta de livros mais emprestados.
    opcional: limitar com ?limit=10
    """
    limit = int(request.args.get("limit", 10))
    loans = [l.to_dict() for l in db.list_loans()]
    books = [b.to_dict() for b in db.list_books()]
    result = report_service.get_most_borrowed_books(loans, books)
    return jsonify(result[:limit])

@bp.route("/users", methods=["GET"])
def users_report():
    """
    Consulta de usuários mais ativos.
    opcional: limitar com ?limit=10
    """
    limit = int(request.args.get("limit", 10))
    loans = [l.to_dict() for l in db.list_loans()]
    users = [u.to_dict() for u in db.list_users()]
    result = report_service.get_most_active_users(loans, users)
    return jsonify(result[:limit])
