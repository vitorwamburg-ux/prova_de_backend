from datetime import datetime, timedelta, timezone
from functools import wraps
import jwt

from flask import Blueprint, jsonify, request, current_app
from werkzeug.security import generate_password_hash, check_password_hash
from database import conectar_banco

# Desenvolvido por Vitor Wamburg

autenticacao_bp = Blueprint("auth", __name__)


def token_required(funcao):
    @wraps(funcao)
    def protegida(*args, **kwargs):
        header = request.headers.get("Authorization", "")

        if not header.startswith("Bearer "):
            return jsonify({
                "erro": True,
                "Aviso": "Token JWT não informado",
                "status": 401
            }), 401

        token = header.split(" ", 1)[1].strip()

        try:
            dados = jwt.decode(
                token,
                current_app.config["JWT_SECRET_KEY"],
                algorithms=["HS256"]
            )
        except jwt.ExpiredSignatureError:
            return jsonify({
                "erro": True,
                "Aviso": "Token expirado",
                "status": 401
            }), 401
        except jwt.InvalidTokenError:
            return jsonify({
                "erro": True,
                "Aviso": "Token inválido",
                "status": 401
            }), 401

        conexao = conectar_banco()
        usuario = conexao.execute("""
            SELECT id, nome, email, perfil
            FROM usuarios
            WHERE id = ?
        """, (dados["usuario_id"],)).fetchone()
        conexao.close()

        if usuario is None:
            return jsonify({
                "erro": True,
                "Aviso": "Usuário não encontrado",
                "status": 401
            }), 401

        return funcao(dict(usuario), *args, **kwargs)

    return protegida


def admin_required(funcao):
    @wraps(funcao)
    def protegida(*args, **kwargs):
        header = request.headers.get("Authorization", "")

        if not header.startswith("Bearer "):
            return jsonify({
                "erro": True,
                "Aviso": "Token JWT não informado",
                "status": 401
            }), 401

        token = header.split(" ", 1)[1].strip()

        try:
            dados = jwt.decode(
                token,
                current_app.config["JWT_SECRET_KEY"],
                algorithms=["HS256"]
            )
        except jwt.ExpiredSignatureError:
            return jsonify({
                "erro": True,
                "Aviso": "Token expirado",
                "status": 401
            }), 401
        except jwt.InvalidTokenError:
            return jsonify({
                "erro": True,
                "Aviso": "Token inválido",
                "status": 401
            }), 401

        conexao = conectar_banco()
        usuario = conexao.execute("""
            SELECT id, nome, email, perfil
            FROM usuarios
            WHERE id = ?
        """, (dados["usuario_id"],)).fetchone()
        conexao.close()

        if usuario is None:
            return jsonify({
                "erro": True,
                "Aviso": "Usuário não encontrado",
                "status": 401
            }), 401

        if usuario["perfil"] != "administrador":
            return jsonify({
                "erro": True,
                "Aviso": "Acesso permitido apenas para administradores",
                "status": 403
            }), 403

        return funcao(dict(usuario), *args, **kwargs)

    return protegida


@autenticacao_bp.route("/cadastro", methods=["POST"])
def cadastrarusuario():
    dados = request.get_json()

    if not dados:
        return jsonify({
            "erro": True,
            "Aviso": "Coloque no formato correto",
            "status": 400
        }), 400

    nome = dados.get("nome")
    email = dados.get("email")
    senha = dados.get("senha")
    perfil = dados.get("perfil", "usuario")

    if not nome or not email or not senha:
        return jsonify({
            "erro": True,
            "Aviso": "Todos os campos obrigatórios",
            "status": 400
        }), 400

    if perfil not in ("usuario", "administrador"):
        return jsonify({
            "erro": True,
            "Aviso": "Perfil deve ser usuario ou administrador",
            "status": 400
        }), 400

    conexao = conectar_banco()

    existente = conexao.execute(
        "SELECT id FROM usuarios WHERE email = ?", (email,)
    ).fetchone()

    if existente:
        conexao.close()
        return jsonify({
            "erro": True,
            "Aviso": "Email já cadastrado",
            "status": 409
        }), 409

    senha_hash = generate_password_hash(senha)

    cursor = conexao.execute("""
        INSERT INTO usuarios (nome, email, senha, perfil)
        VALUES (?, ?, ?, ?)
    """, (nome, email, senha_hash, perfil))

    conexao.commit()
    usuario_id = cursor.lastrowid
    conexao.close()

    return jsonify({
        "Aviso": "Usuário cadastrado com sucesso",
        "dados": {
            "id": usuario_id,
            "nome": nome,
            "email": email,
            "perfil": perfil
        }
    }), 201


@autenticacao_bp.route("/login", methods=["POST"])
def login():
    dados = request.get_json()

    if not dados:
        return jsonify({
            "erro": True,
            "Aviso": "Coloque no formato correto",
            "status": 400
        }), 400

    email = dados.get("email")
    senha = dados.get("senha")

    if not email or not senha:
        return jsonify({
            "erro": True,
            "Aviso": "Email e senha são obrigatórios",
            "status": 400
        }), 400

    conexao = conectar_banco()
    usuario = conexao.execute(
        "SELECT * FROM usuarios WHERE email = ?", (email,)
    ).fetchone()
    conexao.close()

    if usuario is None:
        return jsonify({
            "erro": True,
            "Aviso": "Email ou senha inválidos",
            "status": 401
        }), 401

    senha_correta = check_password_hash(usuario["senha"], senha)

    if not senha_correta:
        return jsonify({
            "erro": True,
            "Aviso": "Email ou senha inválidos",
            "status": 401
        }), 401

    payload = {
        "usuario_id": usuario["id"],
        "perfil": usuario["perfil"],
        "exp": datetime.now(timezone.utc) + timedelta(hours=1)
    }

    token = jwt.encode(
        payload,
        current_app.config["JWT_SECRET_KEY"],
        algorithm="HS256"
    )

    return jsonify({
        "Aviso": "Login realizado com sucesso",
        "token": token,
        "perfil": usuario["perfil"]
    }), 200


@autenticacao_bp.route("/perfil", methods=["GET"])
@token_required
def perfil(usuario):
    return jsonify({
        "Aviso": "Perfil autenticado",
        "dados": usuario
    }), 200
