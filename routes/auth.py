# Deyverson Guedes Lima
import sqlite3
from functools import wraps

from flask import Blueprint, abort, g, jsonify
from flask_jwt_extended import create_access_token, get_jwt_identity, verify_jwt_in_request
from werkzeug.security import check_password_hash, generate_password_hash

from database import get_db
from routes import objeto_json, texto

auth = Blueprint("auth", __name__)


def acesso(administrador=False):
    def decorar(funcao):
        @wraps(funcao)
        def protegida(*args, **kwargs):
            verify_jwt_in_request()
            g.usuario = get_db().execute(
                "SELECT id, nome, email, perfil FROM usuarios WHERE id = ?",
                (get_jwt_identity(),),
            ).fetchone()
            if g.usuario is None:
                abort(401, description="Usuário do token não encontrado.")
            if administrador and g.usuario["perfil"] != "administrador":
                abort(403, description="A operação exige perfil de administrador.")
            return funcao(*args, **kwargs)
        return protegida
    return decorar


@auth.post("/cadastro")
def cadastro():
    dados = objeto_json()
    nome = texto(dados, "nome")
    email = texto(dados, "email").lower()
    senha = dados.get("senha")
    if "@" not in email or email.startswith("@") or email.endswith("@") or any(
        caractere.isspace() for caractere in email
    ):
        abort(400, description="Informe um e-mail válido.")
    if not isinstance(senha, str) or len(senha) < 8 or not senha.strip():
        abort(400, description="A senha deve conter pelo menos 8 caracteres.")
    db = get_db()
    try:
        with db:
            resultado = db.execute(
                "INSERT INTO usuarios (nome, email, senha, perfil) VALUES (?, ?, ?, 'usuario')",
                (nome, email, generate_password_hash(senha)),
            )
    except sqlite3.IntegrityError:
        abort(409, description="E-mail já cadastrado.")
    return jsonify(id=resultado.lastrowid, nome=nome, email=email, perfil="usuario"), 201


@auth.post("/login")
def login():
    dados = objeto_json()
    email = texto(dados, "email").lower()
    senha = dados.get("senha")
    if not isinstance(senha, str) or not senha.strip():
        abort(400, description="Informe a senha.")
    usuario = get_db().execute("SELECT * FROM usuarios WHERE email = ?", (email,)).fetchone()
    if usuario is None or not check_password_hash(usuario["senha"], senha):
        abort(401, description="E-mail ou senha inválidos.")
    return jsonify(access_token=create_access_token(identity=str(usuario["id"])))


@auth.get("/perfil")
@acesso()
def perfil():
    return jsonify(dict(g.usuario))
