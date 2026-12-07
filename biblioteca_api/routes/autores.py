from flask import Blueprint, jsonify, request
from database import conectar_banco

# Desenvolvido por Vitor Wamburg

autores_bp = Blueprint("autores", __name__)


@autores_bp.route("/autores", methods=["GET"])
def listar_autores():
    conexao = conectar_banco()

    autores = conexao.execute("""
        SELECT * FROM autores
        ORDER BY id
    """).fetchall()

    resultado = []

    for autor in autores:
        resultado.append({
            "id": autor["id"],
            "nome": autor["nome"],
            "nacionalidade": autor["nacionalidade"]
        })

    conexao.close()
    return jsonify(resultado), 200


@autores_bp.route("/autores/<int:id>", methods=["GET"])
def consultar_autor(id):
    conexao = conectar_banco()

    autor = conexao.execute(
        "SELECT * FROM autores WHERE id = ?", (id,)
    ).fetchone()

    conexao.close()

    if autor is None:
        return jsonify({
            "erro": True,
            "Aviso": "Autor não encontrado",
            "status": 404
        }), 404

    return jsonify({
        "id": autor["id"],
        "nome": autor["nome"],
        "nacionalidade": autor["nacionalidade"]
    }), 200


@autores_bp.route("/autores", methods=["POST"])
def cadastrar_autor():
    dados = request.get_json()

    if not dados:
        return jsonify({
            "erro": True,
            "Aviso": "Coloque no formato correto",
            "status": 400
        }), 400

    nome = dados.get("nome")
    nacionalidade = dados.get("nacionalidade")

    if not nome:
        return jsonify({
            "erro": True,
            "Aviso": "Todos os campos obrigatórios",
            "status": 400
        }), 400

    conexao = conectar_banco()

    cursor = conexao.execute("""
        INSERT INTO autores (nome, nacionalidade)
        VALUES (?, ?)
    """, (nome, nacionalidade))

    conexao.commit()
    autor_id = cursor.lastrowid
    conexao.close()

    return jsonify({
        "Aviso": "Autor cadastrado com sucesso",
        "dados": {
            "id": autor_id,
            "nome": nome,
            "nacionalidade": nacionalidade
        }
    }), 201


@autores_bp.route("/autores/<int:id>", methods=["PUT"])
def atualizar_autor(id):
    dados = request.get_json()

    if not dados:
        return jsonify({
            "erro": True,
            "Aviso": "Coloque no formato correto",
            "status": 400
        }), 400

    nome = dados.get("nome")
    nacionalidade = dados.get("nacionalidade")

    if not nome:
        return jsonify({
            "erro": True,
            "Aviso": "Todos os campos obrigatórios",
            "status": 400
        }), 400

    conexao = conectar_banco()

    autor = conexao.execute(
        "SELECT * FROM autores WHERE id = ?", (id,)
    ).fetchone()

    if autor is None:
        conexao.close()
        return jsonify({
            "erro": True,
            "Aviso": "Autor não encontrado",
            "status": 404
        }), 404

    conexao.execute("""
        UPDATE autores
        SET nome = ?, nacionalidade = ?
        WHERE id = ?
    """, (nome, nacionalidade, id))

    conexao.commit()
    conexao.close()

    return jsonify({
        "Aviso": "Autor atualizado com sucesso",
        "dados": {
            "id": id,
            "nome": nome,
            "nacionalidade": nacionalidade
        }
    }), 200


@autores_bp.route("/autores/<int:id>", methods=["DELETE"])
def excluir_autor(id):
    conexao = conectar_banco()

    autor = conexao.execute(
        "SELECT * FROM autores WHERE id = ?", (id,)
    ).fetchone()

    if autor is None:
        conexao.close()
        return jsonify({
            "erro": True,
            "Aviso": "Autor não encontrado",
            "status": 404
        }), 404

    livro = conexao.execute("""
        SELECT id FROM livros
        WHERE autor_id = ?
        LIMIT 1
    """, (id,)).fetchone()

    if livro:
        conexao.close()
        return jsonify({
            "erro": True,
            "Aviso": "Não é possível excluir autor relacionado a um livro",
            "status": 409
        }), 409

    conexao.execute("DELETE FROM autores WHERE id = ?", (id,))
    conexao.commit()
    conexao.close()

    return jsonify({
        "Aviso": "Autor excluído com sucesso"
    }), 200
