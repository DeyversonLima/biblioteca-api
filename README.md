# Biblioteca API

Deyverson Guedes Lima

API REST da avaliação prática de Desenvolvimento Back-End da 4ª Menção. Usa Python, Flask, SQLite e JWT.

## Instalação e execução

No PowerShell, dentro da pasta do projeto, execute os comandos abaixo. Use Python 3.10 ou superior.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:JWT_SECRET_KEY = .\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))"
.\.venv\Scripts\python.exe -m flask --app app criar-admin
.\.venv\Scripts\python.exe app.py
```

O comando `criar-admin` solicita nome, e-mail e senha. A API escuta em `http://127.0.0.1:5000`. O SQLite usa `biblioteca.db` e cria as tabelas automaticamente na inicialização. Em instalações persistentes, guarde a chave JWT fora do repositório e reutilize-a entre inicializações.

## Rotas

Envie `Content-Type: application/json` nas requisições com corpo e `Authorization: Bearer <access_token>` nas rotas autenticadas. O cadastro público sempre cria o perfil `usuario`.

| Método | Rota | Acesso | Corpo JSON | Sucesso |
| --- | --- | --- | --- | --- |
| POST | `/cadastro` | Público | nome, email, senha (mínimo de 8 caracteres) | 201 |
| POST | `/login` | Público | email, senha | 200 |
| GET | `/perfil` | Autenticado | — | 200 |
| GET | `/autores` | Autenticado | — | 200 |
| GET | `/autores/<id>` | Autenticado | — | 200 |
| POST | `/autores` | Administrador | nome, nacionalidade opcional | 201 |
| PUT | `/autores/<id>` | Administrador | nome, nacionalidade opcional | 200 |
| DELETE | `/autores/<id>` | Administrador | — | 204 |
| GET | `/livros` | Autenticado | — | 200 |
| GET | `/livros/<id>` | Autenticado | — | 200 |
| POST | `/livros` | Administrador | titulo, autor_id, ano opcional | 201 |
| PUT | `/livros/<id>` | Administrador | titulo, autor_id, ano opcional | 200 |
| DELETE | `/livros/<id>` | Administrador | — | 204 |

O login devolve `access_token`. As consultas de livros incluem o objeto `autor` obtido via JOIN. Use `PUT` para substituir todos os campos editáveis. Campos opcionais omitidos ficam nulos. A exclusão de autor com livros vinculados retorna 409.

Os erros usam o formato `{"erro": "mensagem"}`. Os códigos 400, 401, 403, 404 e 409 indicam entrada inválida, falha de autenticação, permissão insuficiente, recurso inexistente e conflito, respectivamente.

## Testes

A [coleção do Postman](testes/biblioteca.postman_collection.json) cobre os 16 cenários do enunciado e casos adicionais. Crie um administrador com o e-mail `admin@example.test`, importe a coleção, defina a variável `senhaAdmin` com a senha escolhida e execute toda a coleção na ordem original. Use uma base de testes e configure `baseUrl` se precisar de outra porta.

Veja o [resultado da execução](testes/evidencias.md).
