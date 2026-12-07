# Deyverson Guedes Lima
import sqlite3

import click
from flask import current_app, g
from flask.cli import with_appcontext
from werkzeug.security import generate_password_hash

SCHEMA = """
CREATE TABLE IF NOT EXISTS autores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    nacionalidade TEXT
);
CREATE TABLE IF NOT EXISTS livros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    ano INTEGER,
    autor_id INTEGER NOT NULL REFERENCES autores(id) ON DELETE RESTRICT
);
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    senha TEXT NOT NULL,
    perfil TEXT NOT NULL CHECK (perfil IN ('usuario', 'administrador'))
);
CREATE INDEX IF NOT EXISTS idx_livros_autor ON livros(autor_id);
"""


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def fechar_db(_erro=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


@click.command("criar-admin")
@click.option("--nome", prompt=True)
@click.option("--email", prompt=True)
@click.password_option("--senha", prompt="Senha")
@with_appcontext
def criar_admin(nome, email, senha):
    nome, email = nome.strip(), email.strip().lower()
    if not nome or "@" not in email or len(senha) < 8:
        raise click.ClickException("Informe nome, e-mail e senha com pelo menos 8 caracteres.")
    db = get_db()
    try:
        with db:
            db.execute(
                "INSERT INTO usuarios (nome, email, senha, perfil) VALUES (?, ?, ?, 'administrador')",
                (nome, email, generate_password_hash(senha)),
            )
    except sqlite3.IntegrityError as exc:
        raise click.ClickException("E-mail já cadastrado.") from exc
    click.echo("Administrador criado.")


def init_app(app):
    app.teardown_appcontext(fechar_db)
    app.cli.add_command(criar_admin)
    with app.app_context():
        get_db().executescript(SCHEMA)
