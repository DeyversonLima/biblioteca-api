# Deyverson Guedes Lima
import sqlite3

from flask import Blueprint, abort, jsonify, url_for

from database import get_db
from routes import objeto_json, texto
from routes.auth import acesso

autores = Blueprint("autores", __name__, url_prefix="/autores")


def autor_por_id(autor_id):
    autor = get_db().execute("SELECT * FROM autores WHERE id = ?", (autor_id,)).fetchone()
    if autor is None:
        abort(404, description="Autor não encontrado.")
    return dict(autor)


@autores.get("")
@acesso()
def listar():
    linhas = get_db().execute("SELECT * FROM autores ORDER BY id")
    return jsonify([dict(linha) for linha in linhas])


@autores.get("/<int:autor_id>")
@acesso()
def consultar(autor_id):
    if autor_id >= 2**63:
        abort(404, description="Autor não encontrado.")
    return jsonify(autor_por_id(autor_id))


@autores.post("")
@acesso(administrador=True)
def criar():
    dados = objeto_json()
    db = get_db()
    with db:
        resultado = db.execute(
            "INSERT INTO autores (nome, nacionalidade) VALUES (?, ?)",
            (texto(dados, "nome"), texto(dados, "nacionalidade", obrigatorio=False)),
        )
        autor = autor_por_id(resultado.lastrowid)
    return jsonify(autor), 201, {"Location": url_for("autores.consultar", autor_id=autor["id"])}


@autores.put("/<int:autor_id>")
@acesso(administrador=True)
def atualizar(autor_id):
    if autor_id >= 2**63:
        abort(404, description="Autor não encontrado.")
    dados = objeto_json()
    db = get_db()
    with db:
        resultado = db.execute(
            "UPDATE autores SET nome = ?, nacionalidade = ? WHERE id = ?",
            (texto(dados, "nome"), texto(dados, "nacionalidade", obrigatorio=False), autor_id),
        )
        if resultado.rowcount == 0:
            abort(404, description="Autor não encontrado.")
        autor = autor_por_id(autor_id)
    return jsonify(autor)


@autores.delete("/<int:autor_id>")
@acesso(administrador=True)
def excluir(autor_id):
    if autor_id >= 2**63:
        abort(404, description="Autor não encontrado.")
    db = get_db()
    try:
        with db:
            resultado = db.execute("DELETE FROM autores WHERE id = ?", (autor_id,))
            if resultado.rowcount == 0:
                abort(404, description="Autor não encontrado.")
    except sqlite3.IntegrityError:
        abort(409, description="Exclua ou transfira os livros vinculados antes de excluir o autor.")
    return "", 204
