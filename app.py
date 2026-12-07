# Deyverson Guedes Lima
import os
from pathlib import Path

from flask import Flask, jsonify
from flask_jwt_extended import JWTManager
from werkzeug.exceptions import HTTPException

from database import init_app
from routes.auth import auth
from routes.autores import autores
from routes.livros import livros


def create_app(config=None):
    app = Flask(__name__)
    app.config.from_mapping(
        DATABASE=Path(__file__).with_name("biblioteca.db"),
        JWT_SECRET_KEY=os.environ.get("JWT_SECRET_KEY"),
    )
    if config:
        app.config.update(config)
    secret = app.config["JWT_SECRET_KEY"]
    if not secret or len(secret.encode()) < 32:
        raise RuntimeError("Defina JWT_SECRET_KEY com pelo menos 32 bytes.")

    init_app(app)
    jwt = JWTManager(app)
    app.register_blueprint(auth)
    app.register_blueprint(autores)
    app.register_blueprint(livros)

    @app.get("/")
    def inicio():
        return jsonify(
            nome="Biblioteca API",
            status="online",
            rotas={
                "cadastro": "POST /cadastro",
                "login": "POST /login",
                "perfil": "/perfil",
                "autores": "/autores",
                "livros": "/livros",
            },
        )

    @jwt.unauthorized_loader
    def token_ausente(_):
        return jsonify(erro="Token de acesso obrigatório."), 401

    @jwt.invalid_token_loader
    def token_invalido(_):
        return jsonify(erro="Token de acesso inválido."), 401

    @jwt.expired_token_loader
    def token_expirado(_header, _payload):
        return jsonify(erro="Token de acesso expirado."), 401

    @app.errorhandler(HTTPException)
    def erro_http(exc):
        return jsonify(erro=exc.description), exc.code, dict(
            (key, value) for key, value in exc.get_headers()
            if key.lower() != "content-type"
        )

    return app


if __name__ == "__main__":
    create_app().run()
