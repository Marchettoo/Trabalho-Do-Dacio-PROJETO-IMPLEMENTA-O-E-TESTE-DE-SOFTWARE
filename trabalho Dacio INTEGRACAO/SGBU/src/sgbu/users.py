# src/sgbu/users.py
from flask import Blueprint, request, jsonify
from ..db import db
from ..models import User
import uuid

bp = Blueprint("users", __name__, url_prefix="/users")

# -------------------
# CRUD de usuários
# -------------------

@bp.route("/", methods=["GET"])
def list_users():
    """
    Lista todos os usuários cadastrados.
    """
    users = [u.to_dict() for u in db.list_users()]
    return jsonify(users), 200


@bp.route("/", methods=["POST"])
def create_user():
    """
    Cria um novo usuário.
    Espera JSON:
    {
        "nome": "...",
        "matricula": "...",
        "tipo": "...",
        "email": "..."
    }
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON inválido"}), 400

    try:
        new_user = User(
            id=str(uuid.uuid4()),
            nome=data.get("nome", ""),
            matricula=data.get("matricula", ""),
            tipo=data.get("tipo", ""),
            email=data.get("email")
        )
        db.add_user(new_user)
        return jsonify(new_user.to_dict()), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@bp.route("/<user_id>", methods=["GET"])
def get_user(user_id):
    """
    Consulta um usuário pelo ID.
    """
    user = db.get_user(user_id)
    if not user:
        return jsonify({"error": "Usuário não encontrado"}), 404
    return jsonify(user.to_dict()), 200


@bp.route("/<user_id>", methods=["PUT"])
def update_user(user_id):
    """
    Atualiza os dados de um usuário.
    Espera JSON com qualquer campo: nome, matricula, tipo, email
    """
    user = db.get_user(user_id)
    if not user:
        return jsonify({"error": "Usuário não encontrado"}), 404

    data = request.get_json()
    try:
        user.nome = data.get("nome", user.nome)
        user.matricula = data.get("matricula", user.matricula)
        user.tipo = data.get("tipo", user.tipo)
        user.email = data.get("email", user.email)
        db.update_user(user)
        return jsonify(user.to_dict()), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@bp.route("/<user_id>", methods=["DELETE"])
def delete_user(user_id):
    """
    Remove um usuário pelo ID.
    """
    user = db.get_user(user_id)
    if not user:
        return jsonify({"error": "Usuário não encontrado"}), 404
    db.remove_user(user_id)
    return jsonify({"message": "Usuário removido"}), 200
