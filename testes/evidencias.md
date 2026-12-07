# Evid?ncias dos testes

Deyverson Guedes Lima

Execu??o da cole??o Postman via Newman 6.2.1 em 07/12/2026. A API foi executada em localhost com uma base SQLite tempor?ria.

Resultado da execu??o. 19 requisi??es, 31 verifica??es e 0 falhas.

| Cen?rio | HTTP obtido | Verifica??es aprovadas |
| --- | --- | ---: |
| Preparação — login administrativo | 200 | 1/1 |
| 10 — Cadastrar usuário | 201 | 2/2 |
| 11 — Login e emissão de JWT | 200 | 2/2 |
| 12 — Perfil com token | 200 | 2/2 |
| 13 — Perfil sem token | 401 | 2/2 |
| 01 — Cadastrar autor | 201 | 1/1 |
| 02 — Listar autores | 200 | 2/2 |
| 03 — Consultar autor | 200 | 2/2 |
| 04 — Atualizar autor | 200 | 2/2 |
| 14 — Usuário comum tenta cadastrar livro | 403 | 1/1 |
| 06 e 15 — Administrador cadastra livro relacionado | 201 | 2/2 |
| 07 — Listar livros com autores | 200 | 2/2 |
| Consultar livro com autor | 200 | 2/2 |
| Rejeitar exclusão de autor vinculado | 409 | 1/1 |
| 08 — Atualizar livro | 200 | 2/2 |
| 09 — Excluir livro | 204 | 1/1 |
| 05 — Excluir autor | 204 | 1/1 |
| 16 — Consultar registro inexistente | 404 | 2/2 |
| Rejeitar livro com autor excluído | 400 | 1/1 |
