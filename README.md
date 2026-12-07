# Biblioteca API

Deyverson Guedes Lima

API REST da avaliação prática de Desenvolvimento Back-End da 4ª Menção. Usa Python, Flask, SQLite e JWT.

## Instalação e execução

No PowerShell, abra a pasta `biblioteca_api`, onde estão `app.py` e `requirements.txt`. Use Python 3.10 ou superior e execute os comandos abaixo.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:JWT_SECRET_KEY = .\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))"
.\.venv\Scripts\python.exe -m flask --app app criar-admin
.\.venv\Scripts\python.exe app.py
```

O comando `criar-admin` solicita nome, e-mail e senha. A API escuta em `http://127.0.0.1:5000`. O SQLite usa `biblioteca.db` e cria as tabelas automaticamente na inicialização. Em instalações persistentes, guarde a chave JWT fora do repositório e reutilize-a entre inicializações.

Abra `http://127.0.0.1:5000/` no navegador para conferir o status da API e a lista de rotas em JSON.

## Rotas

Envie `Content-Type: application/json` nas requisições com corpo e `Authorization: Bearer <access_token>` nas rotas autenticadas. O cadastro público sempre cria o perfil `usuario`.

| Método | Rota | Acesso | Corpo JSON | Sucesso |
| --- | --- | --- | --- | --- |
| GET | `/` | Público | — | 200 |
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

## Login e consulta de perfil no Thunder Client

1. Com a API em execução, crie uma requisição **POST** para `http://127.0.0.1:5000/login`.
2. Em **Body → JSON**, informe o e-mail e a senha da conta criada. Use `admin@example.test` se foi esse o e-mail escolhido ao criar o administrador.

   ```json
   {
     "email": "admin@example.test",
     "senha": "SUA_SENHA"
   }
   ```

3. Clique em **Send**. Com **200 OK**, copie o valor de `access_token` da resposta, sem aspas.
4. Crie uma requisição **GET** para `http://127.0.0.1:5000/perfil`. Em **Headers**, adicione o cabeçalho `Authorization` com o valor `Bearer SEU_TOKEN`. Substitua `SEU_TOKEN` pelo token copiado e mantenha o espaço após `Bearer`.
5. Clique em **Send** para ver o perfil em JSON. Use o mesmo cabeçalho para consultar `GET /autores` e `GET /livros`.

Se `GET /perfil` devolver **401**, confira se o cabeçalho foi enviado e faça login novamente caso o token tenha expirado.

## Testes

A [coleção do Postman](testes/biblioteca.postman_collection.json) cobre os 16 cenários do enunciado e casos adicionais. Crie um administrador com o e-mail `admin@example.test`, importe a coleção, defina a variável `senhaAdmin` com a senha escolhida e execute toda a coleção na ordem original. Use uma base de testes e configure `baseUrl` se precisar de outra porta.

Veja o [resultado da execução](testes/evidencias.md).
