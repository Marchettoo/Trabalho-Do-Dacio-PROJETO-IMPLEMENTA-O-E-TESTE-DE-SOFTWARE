# src/sgbu/models.py
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Optional, List

@dataclass
class User:
    id: str
    nome: str
    matricula: str
    tipo: str
    email: Optional[str] = None
    ativoDeRegistro: str = datetime.now().isoformat()
    status: str = "ATIVO"

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict):
        # garantia de campos válidos
        return cls(
            id=str(data.get("id", "")),
            nome=str(data.get("nome", "")),
            matricula=str(data.get("matricula", "")),
            tipo=str(data.get("tipo", "")),
            email=data.get("email"),
            ativoDeRegistro=data.get("ativoDeRegistro", datetime.now().isoformat()),
            status=data.get("status", "ATIVO")
        )


@dataclass
class Book:
    id: str
    titulo: str
    autores: List[str]
    isbn: str
    ano: int
    copiasTotal: int
    copiasDisponiveis: int
    status: str = "DISPONIVEL"

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id=str(data.get("id", "")),
            titulo=str(data.get("titulo", "")),
            autores=list(data.get("autores") or []),
            isbn=str(data.get("isbn", "")),
            ano=int(data.get("ano", 0)),
            copiasTotal=int(data.get("copiasTotal", 0)),
            copiasDisponiveis=int(data.get("copiasDisponiveis", 0)),
            status=data.get("status", "DISPONIVEL")
        )


@dataclass
class Loan:
    id: str
    user_id: str
    book_id: str
    loan_date: str
    return_date: Optional[str] = None
    status: str = "active"

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id=str(data.get("id", "")),
            user_id=str(data.get("user_id", "")),
            book_id=str(data.get("book_id", "")),
            loan_date=str(data.get("loan_date", "")),
            return_date=data.get("return_date"),
            status=data.get("status", "active")
        )
