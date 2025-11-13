# src/sgbu/books.py
from flask import Blueprint, jsonify, request
from .db import db
from .models import Book
import uuid
import re

bp = Blueprint("books", __name__, url_prefix="/books")

# --- Helpers de validação ---
def _valid_isbn(isbn: str) -> bool:
    if not isbn or not isinstance(isbn, str):
        return False
    isbn_clean = isbn.replace("-", "").replace(" ", "")
    return len(isbn_clean) in (10, 13) and isbn_clean.isdigit()

def _valid_autores(autores):
    if not autores or (isinstance(autores, list) and len(autores) == 0):
        return False
    if isinstance(autores, list):
        for a in autores:
            if not isinstance(a, str) or len(a.strip()) == 0:
                return False
        return True
    return False

def _parse_autores_field(val):
    if isinstance(val, list):
        return [a.strip() for a in val if a and a.strip()]
    if isinstance(val, str):
        return [a.strip() for a in val.split(",") if a.strip()]
    return []

# --- Endpoints ---

@bp.route("/", methods=["GET"])
def list_books():
    """Lista todos os livros (com filtros opcionais)."""
    q = request.args.get("q")
    tipo = request.args.get("status")  # DISPONIVEL/INDISPONIVEL
    livros = db.list_books()
    out = []
    for b in livros:
        if q:
            if q.lower() not in (b.titulo or "").lower() and q.lower() not in (b.isbn or "").lower():
                continue
        if tipo:
            if (b.status or "").upper() != tipo.upper():
                continue
        out.append(b.to_dict())
    return jsonify(out)

@bp.route("/", methods=["POST"])
def create_book():
    """Criar novo livro. Campos obrigatórios: titulo, autores, isbn, ano, copiasTotal"""
    data = request.json or request.form
    titulo = data.get("titulo")
    autores = _parse_autores_field(data.get("autores") or [])
    isbn = data.get("isbn")
    try:
        ano = int(data.get("ano")) if data.get("ano") is not None else None
    except ValueError:
        ano = None
    try:
        copiasTotal = int(data.get("copiasTotal", 1))
        copiasDisponiveis = int(data.get("copiasDisponiveis", copiasTotal))
    except ValueError:
        return jsonify({"error": "copiasTotal e copiasDisponiveis devem ser números inteiros"}), 400

    # validações
    errors = []
    if not titulo or len(titulo.strip()) == 0:
        errors.append("titulo é obrigatório")
    if not _valid_autores(autores):
        errors.append("autores inválidos")
    if not isbn or not _valid_isbn(isbn):
        errors.append("isbn inválido (deve ser ISBN-10 ou ISBN-13)")
    if ano is None:
        errors.append("ano inválido")
    if copiasTotal < 0 or copiasDisponiveis < 0 or copiasDisponiveis > copiasTotal:
        errors.append("quantidades inválidas")

    if errors:
        return jsonify({"errors": errors}), 400

    # ISBN único
    if db.find_book_by_isbn(isbn):
        return jsonify({"error": "ISBN já cadastrado"}), 400

    bid = f"b{str(int(uuid.uuid4().int % 1000000))}"
    book = Book(id=bid, titulo=titulo.strip(), autores=autores, isbn=isbn.strip(),
                ano=ano, copiasTotal=copiasTotal, copiasDisponiveis=copiasDisponiveis,
                status=("DISPONIVEL" if copiasDisponiveis > 0 else "INDISPONIVEL"))
    db.add_book(book)
    return jsonify(book.to_dict()), 201

@bp.route("/<book_id>", methods=["GET"])
def get_book(book_id):
    b = db.find_book_by_id(book_id)
    if not b:
        return jsonify({"error": "Livro não encontrado"}), 404
    return jsonify(b.to_dict())

@bp.route("/<book_id>", methods=["PUT"])
def update_book(book_id):
    b = db.find_book_by_id(book_id)
    if not b:
        return jsonify({"error": "Livro não encontrado"}), 404

    data = request.json or request.form
    titulo = data.get("titulo", None)
    autores = data.get("autores", None)
    if autores is not None:
        autores = _parse_autores_field(autores)
        if not _valid_autores(autores):
            return jsonify({"error": "autores inválidos"}), 400
    isbn = data.get("isbn", None)
    if isbn is not None and not _valid_isbn(isbn):
        return jsonify({"error": "isbn inválido"}), 400
    ano = None
    if data.get("ano") is not None:
        try:
            ano = int(data.get("ano"))
        except ValueError:
            return jsonify({"error": "ano inválido"}), 400
    copiasTotal = None
    copiasDisponiveis = None
    if data.get("copiasTotal") is not None:
        try:
            copiasTotal = int(data.get("copiasTotal"))
        except ValueError:
            return jsonify({"error": "copiasTotal inválido"}), 400
    if data.get("copiasDisponiveis") is not None:
        try:
            copiasDisponiveis = int(data.get("copiasDisponiveis"))
        except ValueError:
            return jsonify({"error": "copiasDisponiveis inválido"}), 400

    # se isbn novo e já cadastrado em outro livro -> erro
    if isbn and db.find_book_by_isbn(isbn) and db.find_book_by_isbn(isbn).id != b.id:
        return jsonify({"error": "ISBN já cadastrado em outro livro"}), 400

    # aplicar atualização
    updated = db.update_book(b.id,
                             titulo=(titulo.strip() if titulo else None),
                             autores=autores if autores is not None else None,
                             isbn=(isbn.strip() if isbn else None),
                             ano=ano,
                             copiasTotal=copiasTotal,
                             copiasDisponiveis=copiasDisponiveis)
    if not updated:
        return jsonify({"error": "Falha ao atualizar"}), 500
    b2 = db.find_book_by_id(b.id)
    return jsonify(b2.to_dict())

@bp.route("/<book_id>", methods=["DELETE"])
def delete_book(book_id):
    b = db.find_book_by_id(book_id)
    if not b:
        return jsonify({"error": "Livro não encontrado"}), 404
    # db.delete_book retornará False se houver empréstimos ativos
    ok = db.delete_book(b.id)
    if not ok:
        return jsonify({"error": "Não é possível remover: existem empréstimos ativos para este livro"}), 400
    return jsonify({"message": "Livro removido"}), 200

# Endpoints utilitários para integração manual / debug
@bp.route("/<book_id>/mark_loaned", methods=["POST"])
def mark_loaned(book_id):
    ok = db.mark_loaned(book_id)
    if not ok:
        return jsonify({"error": "Livro não encontrado ou sem cópias disponíveis"}), 400
    b = db.find_book_by_id(book_id)
    return jsonify(b.to_dict())

@bp.route("/<book_id>/mark_available", methods=["POST"])
def mark_available(book_id):
    ok = db.mark_available(book_id)
    if not ok:
        return jsonify({"error": "Livro não encontrado"}), 400
    b = db.find_book_by_id(book_id)
    return jsonify(b.to_dict())
