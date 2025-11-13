# 📚 SGBU – Sistema de Gestão de Biblioteca Universitária

> Aplicação completa em **Python + Flask**, desenvolvida com **TDD (Test-Driven Development)**.  
> Implementa os módulos de **Usuários**, **Livros**, **Empréstimos** e **Relatórios**, com integração entre todos.

---

## 🚀 Sumário
- [Visão Geral](#-visão-geral)
- [Funcionalidades Principais](#-funcionalidades-principais)
- [Arquitetura do Projeto](#-arquitetura-do-projeto)
- [Instalação e Configuração](#-instalação-e-configuração)
- [Execução da Aplicação](#-execução-da-aplicação)
- [Testes Automatizados (TDD)](#-testes-automatizados-tdd)
- [Cache dos Testes](#-cache-dos-testes)
- [Endpoints da API](#-endpoints-da-api)
- [Scripts Úteis](#-scripts-úteis)
- [Equipe de Desenvolvimento](#-equipe-de-desenvolvimento)
- [Licença](#-licença)

---

## 📖 Visão Geral

O **SGBU** é um sistema modular para gerenciar uma biblioteca universitária.  
Foi construído seguindo práticas de **desenvolvimento orientado a testes (TDD)**, com arquitetura modular, banco de dados em cache (`.pkl`) e integração entre todos os módulos:

- **Usuários:** CRUD de usuários.
- **Livros:** CRUD de livros e controle de disponibilidade.
- **Empréstimos:** Registro de empréstimos e devoluções.
- **Relatórios:** Geração de estatísticas (livros mais emprestados, usuários mais ativos).

---

## ⚙️ Funcionalidades Principais

| Módulo | Descrição | Integração |
|:--|:--|:--|
| **Usuários** | Cadastrar, editar, listar e remover usuários | Empréstimos |
| **Livros** | Cadastrar, editar, listar e remover livros; controlar status (disponível/emprestado) | Empréstimos |
| **Empréstimos** | Registrar empréstimos e devoluções | Usuários + Livros |
| **Relatórios** | Livros mais emprestados e usuários mais ativos | Todos os módulos |

---

## 🧩 Arquitetura do Projeto

SGBU/
├── src/
│ └── sgbu/
│ ├── init.py
│ ├── app.py # Arquivo principal Flask
│ ├── models.py # Modelos de dados (User, Book, Loan)
│ ├── db.py # Persistência simples via pickle (.pkl)
│ ├── users.py # CRUD de usuários
│ ├── books.py # CRUD de livros
│ ├── loans.py # Controle de empréstimos
│ └── reports.py # Relatórios
├── tests/
│ ├── conftest.py # Configuração do pytest + cache
│ ├── test_users.py
│ ├── test_books.py
│ ├── test_loans.py
│ └── test_reports.py
├── pytest.ini # Configura pytest + cache
├── requirements.txt # Dependências do projeto
└── README.md # Este arquivo

---

## 🧰 Instalação e Configuração

### 1. Clonar o repositório
```bash
git clone https://github.com/seu-usuario/sgbu.git
cd sgbu
Linux / macOS

2. Criar ambiente virtual

Linux / macOS

python -m venv .venv
source .venv/bin/activate


Windows (PowerShell)

python -m venv .venv
.\.venv\Scripts\Activate.ps1

3. Instalar dependências
pip install --upgrade pip
pip install -r requirements.txt

▶️ Execução da Aplicação

Execute o servidor Flask:

python -m src.sgbu.app


A aplicação ficará disponível em:

http://localhost:5000


Exemplo de resposta do endpoint raiz:

{
  "service": "SGBU - Biblioteca",
  "routes": ["/users", "/books", "/loans", "/reports"]
}

Testes Automatizados (TDD)

Os testes estão organizados no diretório tests/ e podem ser executados com o comando:

pytest -q


Para rodar um arquivo específico:

pytest tests/test_books.py -v


Para rodar um teste específico:

pytest tests/test_books.py::test_add_book -v

💾 Cache dos Testes
O projeto utiliza o diretório padrão do pytest:
.pytest_cache/

Cada execução:


Cria dados temporários (db_users.pkl, db_books.pkl, etc);


Executa os testes com esses arquivos;


Limpa automaticamente o cache ao final (ideal para TDD e CI/CD).


Para limpar manualmente:
rm -rf .pytest_cache
# ou no PowerShell:
Remove-Item -Recurse -Force .pytest_cache


🔗 Endpoints da API
👤 Usuários (/users)
MétodoEndpointDescriçãoGET/users/Lista todos os usuáriosPOST/users/Cria novo usuárioGET/users/<id>Busca um usuário específicoPUT/users/<id>Atualiza dados do usuárioDELETE/users/<id>Remove usuário

📚 Livros (/books)
MétodoEndpointDescriçãoGET/books/Lista todos os livrosPOST/books/Adiciona novo livroGET/books/<id>Busca um livro específicoPUT/books/<id>Atualiza informações do livroDELETE/books/<id>Remove livro do acervo

🔄 Empréstimos (/loans)
MétodoEndpointDescriçãoPOST/loans/loanCria um empréstimoPOST/loans/<loan_id>/returnRealiza devoluçãoGET/loans/Lista todos os empréstimos

📊 Relatórios (/reports)
MétodoEndpointDescriçãoGET/reports/booksLivros mais emprestadosGET/reports/usersUsuários mais ativos

🧪 Scripts Úteis
Rodar servidor
python -m src.sgbu.app

Rodar testes
pytest -q

Atualizar dependências
pip install -r requirements.txt

Limpar cache
rm -rf .pytest_cache


👨‍💻 Equipe de Desenvolvimento
EquipeResponsávelFunçãoEquipe 1Cadastro de UsuáriosCRUD de usuáriosEquipe 2Catálogo de LivrosCRUD e disponibilidadeEquipe 3Empréstimos e DevoluçõesControle de empréstimosEquipe 4RelatóriosEstatísticas e análise de dados

📝 Licença
Este projeto é distribuído sob a licença MIT License.
Sinta-se livre para usar, modificar e distribuir.

💡 Dica final
Para automatizar o ambiente de testes TDD, crie um script (opcional):
#!/bin/bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q


Feito com 💙 por todas as equipes do SGBU
Sistema desenvolvido com TDD, integração total e cache automático.

---

Quer que eu gere também um **`README.md` no formato Markdown com badges do GitHub (Build, Python version, License)** e uma **imagem ilustrativa da arquitetura (diagrama do fluxo dos módulos)** para deixar o projeto pronto para o GitHub?
