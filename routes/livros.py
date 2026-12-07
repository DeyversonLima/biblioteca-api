# Deyverson Guedes Lima
import sqlite3

from flask import Blueprint, abort, jsonify, url_for

from database import get_db
from routes import objeto_json, texto
from routes.auth import acesso

livros = Blueprint("livros", __name__, url_prefix="/livros")

CONSULTA = """
SELECT l.id, l.titulo, l.ano, l.autor_id, a.nome, a.nacionalidade
FROM livros AS l JOIN autores AS a ON l.autor_id = a.id
"""


def serializar(livro):
    return {
        "id": livro["id"], "titulo": livro["titulo"], "ano": livro["ano"],
        "autor_id": livro["autor_id"],
        "autor": {
            "id": livro["autor_id"], "nome": livro["nome"],
            "nacionalidade": livro["nacionalidade"],
        },
    }


def livro_por_id(livro_id):
    livro = get_db().execute(CONSULTA + " WHERE l.id = ?", (livro_id,)).fetchone()
    if livro is None:
        abort(404, description="Livro não encontrado.")
    return serializar(livro)


def campos_livro():
    dados = objeto_json()
    titulo = texto(dados, "titulo")
    ano, autor_id = dados.get("ano"), dados.get("autor_id")
    if ano is not None and (type(ano) is not int or not -(2**63) <= ano < 2**63):
        abort(400, description="ano deve ser um inteiro de 64 bits.")
    if type(autor_id) is not int or not 0 < autor_id < 2**63:
        abort(400, description="autor_id deve ser um inteiro positivo de 64 bits.")
    return titulo, ano, autor_id


@livros.get("")
@acesso()
def listar():
    linhas = get_db().execute(CONSULTA + " ORDER BY l.id")
    return jsonify([serializar(linha) for linha in linhas])


@livros.get("/<int:livro_id>")
@acesso()
def consultar(livro_id):
    if livro_id >= 2**63:
        abort(404, description="Livro não encontrado.")
    return jsonify(livro_por_id(livro_id))


@livros.post("")
@acesso(administrador=True)
def criar():
    campos = campos_livro()
    db = get_db()
    try:
        with db:
            resultado = db.execute(
                "INSERT INTO livros (titulo, ano, autor_id) VALUES (?, ?, ?)", campos
            )
            livro = livro_por_id(resultado.lastrowid)
    except sqlite3.IntegrityError:
        abort(400, description="autor_id deve referenciar um autor existente.")
    return jsonify(livro), 201, {"Location": url_for("livros.consultar", livro_id=livro["id"])}


@livros.put("/<int:livro_id>")
@acesso(administrador=True)
def atualizar(livro_id):
    if livro_id >= 2**63:
        abort(404, description="Livro não encontrado.")
    campos = campos_livro()
    db = get_db()
    try:
        with db:
            resultado = db.execute(
                "UPDATE livros SET titulo = ?, ano = ?, autor_id = ? WHERE id = ?",
                (*campos, livro_id),
            )
            if resultado.rowcount == 0:
                abort(404, description="Livro não encontrado.")
            livro = livro_por_id(livro_id)
    except sqlite3.IntegrityError:
        abort(400, description="autor_id deve referenciar um autor existente.")
    return jsonify(livro)


@livros.delete("/<int:livro_id>")
@acesso(administrador=True)
def excluir(livro_id):
    if livro_id >= 2**63:
        abort(404, description="Livro não encontrado.")
    db = get_db()
    with db:
        resultado = db.execute("DELETE FROM livros WHERE id = ?", (livro_id,))
        if resultado.rowcount == 0:
            abort(404, description="Livro não encontrado.")
    return "", 204
