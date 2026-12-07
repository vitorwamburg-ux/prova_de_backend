Você foi contratado para desenvolver uma API REST para gerenciar uma biblioteca. O sistema deverá permitir o cadastro, consulta, atualização e exclusão de registros, utilizando Python, Flask e SQLite.

A aplicação deverá seguir os princípios de modularização estudados nas aulas, separando as responsabilidades em arquivos e Blueprints.

Além das operações tradicionais de CRUD, o sistema deverá implementar tratamento de erros, padronização das respostas HTTP e autenticação utilizando JWT.

O objetivo é desenvolver uma aplicação organizada, funcional e segura, seguindo os conceitos trabalhados durante as últimas aulas.

Desenvolva uma API REST para gerenciamento de uma Biblioteca, contemplando três módulos principais:

Autores: gerenciamento dos autores cadastrados.

Livros: gerenciamento dos livros e relacionamento com autores.

Autenticação: cadastro, login e proteção de rotas utilizando JWT.

O banco de dados deverá ser implementado utilizando SQLite.

Estrutura do Projeto:

biblioteca_api/
│
├── app.py
├── database.py
├── biblioteca.db
├── requirements.txt
├── README.md
│
└── routes/
    ├── __init__.py
    ├── autores.py
    ├── livros.py
    └── auth.py

Banco de Dados:

Crie um banco de dados SQLite com as seguintes tabelas:

Tabela autores
Campo    Tipo    Restrição
id    INTEGER    PRIMARY KEY
nome    TEXT    NOT NULL
nacionalidade    TEXT    Opcional

Tabela livros
Campo    Tipo    Restrição
id    INTEGER    PRIMARY KEY
titulo    TEXT    NOT NULL
ano    INTEGER    Opcional
autor_id    INTEGER    FOREIGN KEY

Tabela usuarios
Campo    Tipo    Restrição
id    INTEGER    PRIMARY KEY
nome    TEXT    NOT NULL
email    TEXT    UNIQUE
senha    TEXT    NOT NULL
perfil    TEXT    usuario ou administrador

CRUD de Autores:

Implemente as seguintes rotas:

Método

Endpoint

Funcionalidade

GET

/autores

Listar todos os autores

GET

/autores/<id>

Consultar autor específico

POST

/autores

Cadastrar autor

PUT

/autores/<id>

Atualizar autor

DELETE

/autores/<id>

Excluir autor

Requisitos:

Validar os campos obrigatórios.

Verificar se o autor existe antes de atualizar ou excluir.

Retornar os dados em formato JSON.

Utilizar códigos HTTP adequados.



CRUD de livros

Implemente as seguintes rotas:

Método

Endpoint

Funcionalidade

GET

/livros

Listar todos os livros

GET

/livros/<id>

Consultar livro específico

POST

/livros

Cadastrar livro

PUT

/livros/<id>

Atualizar livro

DELETE

/livros/<id>

Excluir livro

Requisitos:

Todo livro deverá estar relacionado a um autor existente.

Validar os campos obrigatórios.

Verificar se o livro existe antes de atualizar ou excluir.

Permitir consultar os dados do autor relacionado ao livro.

Utilizar JOIN nas consultas que necessitarem combinar informações das tabelas.



Autenticação com JWT

Implemente as funcionalidades de autenticação.

Método

Endpoint

Funcionalidade

POST

/cadastro

Cadastrar usuário

POST

/login

Realizar login

GET

/perfil

Consultar perfil autenticado

Requisitos:

Utilizar generate_password_hash() para armazenar senhas.



Testes obrigatórios
O estudante deverá testar a aplicação utilizando Postman ou Thunder Client.

Os seguintes cenários deverão ser demonstrados:
1. Cadastrar um autor.
2. Consultar todos os autores.
3. Consultar um autor pelo identificador.
4. Atualizar um autor.
5. Excluir um autor.
6. Cadastrar um livro relacionado a um autor.
7. Consultar livros com informações dos autores.
8. Atualizar um livro.
9. Excluir um livro.
10. Cadastrar um usuário.
11. Realizar login e obter o JWT.
12. Acessar /perfil com token válido.
13. Tentar acessar /perfil sem token.
14. Tentar cadastrar um livro como usuário comum.
15. Cadastrar um livro como administrador.
16. Tentar consultar um registro inexistente.
Os testes deverão demonstrar tanto situações de sucesso quanto situações de erro. Você deverá colocar seu nome completo em pelo menos uma linha de código de todos seus arquivos.

