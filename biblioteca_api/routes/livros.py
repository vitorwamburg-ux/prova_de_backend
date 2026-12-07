from flask import Blueprint, jsonify, request
from database import conectar_banco
from routes.auth import admin_required

# Desenvolvido por Vitor Wamburg

livros_bp = Blueprint("livros", __name__)


@livros_bp.route("/livros", methods=["GET"])
def listar_livros():
    conexao = conectar_banco()

    livros = conexao.execute("""
        SELECT
            livros.id,
            livros.titulo,
            livros.ano,
            autores.id AS autor_id,
            autores.nome AS autor_nome,
            autores.nacionalidade
        FROM livros
        JOIN autores ON livros.autor_id = autores.id
        ORDER BY livros.id
    """).fetchall()

    resultado = []

    for livro in livros:
        resultado.append({
            "id": livro["id"],
            "titulo": livro["titulo"],
            "ano": livro["ano"],
            "autor": {
                "id": livro["autor_id"],
                "nome": livro["autor_nome"],
                "nacionalidade": livro["nacionalidade"]
            }
        })

    conexao.close()
    return jsonify(resultado), 200


@livros_bp.route("/livros/<int:id>", methods=["GET"])
def buscar_livros(id):
    conexao = conectar_banco()

    livro = conexao.execute("""
        SELECT
            livros.id,
            livros.titulo,
            livros.ano,
            autores.id AS autor_id,
            autores.nome AS autor_nome,
            autores.nacionalidade
        FROM livros
        JOIN autores ON livros.autor_id = autores.id
        WHERE livros.id = ?
    """, (id,)).fetchone()

    conexao.close()

    if livro is None:
        return jsonify({
            "erro": True,
            "Aviso": "Livro não encontrado",
            "status": 404
        }), 404

    return jsonify({
        "id": livro["id"],
        "titulo": livro["titulo"],
        "ano": livro["ano"],
        "autor": {
            "id": livro["autor_id"],
            "nome": livro["autor_nome"],
            "nacionalidade": livro["nacionalidade"]
        }
    }), 200


@livros_bp.route("/livros", methods=["POST"])
@admin_required
def cadastrarlivro(usuario):
    dados = request.get_json()

    if not dados:
        return jsonify({
            "erro": True,
            "Aviso": "Coloque no formato correto",
            "status": 400
        }), 400

    titulo = dados.get("titulo")
    ano = dados.get("ano")
    autor_id = dados.get("autor_id")

    if not titulo or not autor_id:
        return jsonify({
            "erro": True,
            "Aviso": "Todos os campos obrigatórios",
            "status": 400
        }), 400

    conexao = conectar_banco()

    autor = conexao.execute(
        "SELECT id FROM autores WHERE id = ?", (autor_id,)
    ).fetchone()

    if autor is None:
        conexao.close()
        return jsonify({
            "erro": True,
            "Aviso": "Autor informado não existe",
            "status": 404
        }), 404

    cursor = conexao.execute("""
        INSERT INTO livros (titulo, ano, autor_id)
        VALUES (?, ?, ?)
    """, (titulo, ano, autor_id))

    conexao.commit()
    livro_id = cursor.lastrowid
    conexao.close()

    return jsonify({
        "Aviso": "Livro cadastrado com sucesso",
        "dados": {
            "id": livro_id,
            "titulo": titulo,
            "ano": ano,
            "autor_id": autor_id
        }
    }), 201


@livros_bp.route("/livros/<int:id>", methods=["PUT"])
@admin_required
def atualizarlivro(usuario, id):
    dados = request.get_json()

    if not dados:
        return jsonify({
            "erro": True,
            "Aviso": "Coloque no formato correto",
            "status": 400
        }), 400

    titulo = dados.get("titulo")
    ano = dados.get("ano")
    autor_id = dados.get("autor_id")

    if not titulo or not autor_id:
        return jsonify({
            "erro": True,
            "Aviso": "Todos os campos obrigatórios",
            "status": 400
        }), 400

    conexao = conectar_banco()

    livro = conexao.execute(
        "SELECT id FROM livros WHERE id = ?", (id,)
    ).fetchone()

    if livro is None:
        conexao.close()
        return jsonify({
            "erro": True,
            "Aviso": "Livro não encontrado",
            "status": 404
        }), 404

    autor = conexao.execute(
        "SELECT id FROM autores WHERE id = ?", (autor_id,)
    ).fetchone()

    if autor is None:
        conexao.close()
        return jsonify({
            "erro": True,
            "Aviso": "Autor informado não existe",
            "status": 404
        }), 404

    conexao.execute("""
        UPDATE livros
        SET titulo = ?, ano = ?, autor_id = ?
        WHERE id = ?
    """, (titulo, ano, autor_id, id))

    conexao.commit()
    conexao.close()

    return jsonify({
        "Aviso": "Livro atualizado com sucesso",
        "dados": {
            "id": id,
            "titulo": titulo,
            "ano": ano,
            "autor_id": autor_id
        }
    }), 200


@livros_bp.route("/livros/<int:id>", methods=["DELETE"])
@admin_required
def excluirlivro(usuario, id):
    conexao = conectar_banco()

    livro = conexao.execute(
        "SELECT id FROM livros WHERE id = ?", (id,)
    ).fetchone()

    if livro is None:
        conexao.close()
        return jsonify({
            "erro": True,
            "Aviso": "Livro não encontrado",
            "status": 404
        }), 404

    conexao.execute("DELETE FROM livros WHERE id = ?", (id,))
    conexao.commit()
    conexao.close()

    return jsonify({
        "Aviso": "Livro excluído com sucesso"
    }), 200
