# Deyverson Guedes Lima
from flask import abort, request


def objeto_json():
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        abort(400, description="Envie um objeto JSON válido.")
    return dados


def texto(dados, campo, obrigatorio=True):
    valor = dados.get(campo)
    if valor is None and not obrigatorio:
        return None
    if not isinstance(valor, str) or not valor.strip():
        abort(400, description=f"{campo} deve ser um texto não vazio.")
    return valor.strip()
